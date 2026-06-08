#!/usr/bin/env python3
# %% [markdown]
# # ROS2 카메라 토픽 왜곡 보정 및 재발행
#
# 외장 카메라 노드에서 발행되는 `sensor_msgs/Image` 토픽을 구독하고,
# `camera_info.yaml` 의 캘리브레이션 파라미터로 왜곡을 보정한 뒤
# 새로운 이미지 토픽으로 발행합니다.
#
# **기본 토픽**
# - 입력: `/camera/image_raw`
# - 출력: `/camera/image_undistorted`
# - CameraInfo 출력: `/camera/camera_info_undistorted`
#
# **실행 예시**
# ```bash
# ros2 run <패키지명> 05.01.01.1.OpenCV-Calib-Topic.py
# ```
#
# 또는 파라미터를 바꿔 실행:
# ```bash
# ros2 run <패키지명> 05.01.01.1.OpenCV-Calib-Topic.py --ros-args \
#   -p input_topic:=/usb_cam/image_raw \
#   -p output_topic:=/usb_cam/image_undistorted \
#   -p camera_info_yaml:=camera_info.yaml
# ```

# %%
import os

import cv2
import numpy as np
import rclpy
import yaml
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo, Image


class CameraUndistortPublisher(Node):
    """Subscribe to a camera Image topic, undistort frames, and republish them."""

    def __init__(self):
        super().__init__("camera_undistort_publisher")

        self.declare_parameter("input_topic", "/camera/image_raw")
        self.declare_parameter("output_topic", "/camera/image_undistorted")
        self.declare_parameter("camera_info_topic", "/camera/camera_info_undistorted")
        self.declare_parameter("camera_info_yaml", "camera_info.yaml")
        self.declare_parameter("show_preview", False)

        self.input_topic = self.get_parameter("input_topic").value
        self.output_topic = self.get_parameter("output_topic").value
        self.camera_info_topic = self.get_parameter("camera_info_topic").value
        self.yaml_path = self.get_parameter("camera_info_yaml").value
        self.show_preview = bool(self.get_parameter("show_preview").value)

        self.camera_matrix, self.dist_coeffs = self.load_calibration(self.yaml_path)
        self.bridge = CvBridge()
        self.map1 = None
        self.map2 = None
        self.map_size = None

        self.image_pub = self.create_publisher(Image, self.output_topic, 10)
        self.info_pub = self.create_publisher(CameraInfo, self.camera_info_topic, 10)
        self.image_sub = self.create_subscription(
            Image,
            self.input_topic,
            self.image_callback,
            10,
        )

        self.get_logger().info(f"입력 토픽: {self.input_topic}")
        self.get_logger().info(f"보정 이미지 출력 토픽: {self.output_topic}")
        self.get_logger().info(f"보정 CameraInfo 출력 토픽: {self.camera_info_topic}")
        self.get_logger().info(f"캘리브레이션 파일: {os.path.abspath(self.yaml_path)}")
        self.get_logger().info(
            "fx={:.1f}, fy={:.1f}, cx={:.1f}, cy={:.1f}".format(
                self.camera_matrix[0, 0],
                self.camera_matrix[1, 1],
                self.camera_matrix[0, 2],
                self.camera_matrix[1, 2],
            )
        )

    def load_calibration(self, yaml_path):
        if not os.path.exists(yaml_path):
            raise FileNotFoundError(
                f"{yaml_path} 파일이 없습니다. 먼저 캘리브레이션을 실행하세요."
            )

        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        # 프로젝트의 camera_info.yaml 형식과 ROS camera_calibration YAML 형식을 모두 지원합니다.
        if "camera_matrix" not in data:
            raise KeyError("camera_info.yaml 에 'camera_matrix' 항목이 없습니다.")

        camera_matrix_data = data["camera_matrix"]
        if isinstance(camera_matrix_data, dict):
            camera_matrix_data = camera_matrix_data["data"]
        camera_matrix = np.array(camera_matrix_data, dtype=np.float64).reshape(3, 3)

        dist_data = data.get("dist_coeff", data.get("distortion_coefficients"))
        if dist_data is None:
            raise KeyError(
                "camera_info.yaml 에 'dist_coeff' 또는 'distortion_coefficients' 항목이 없습니다."
            )
        if isinstance(dist_data, dict):
            dist_data = dist_data["data"]
        dist_coeffs = np.array(dist_data, dtype=np.float64).reshape(1, -1)

        return camera_matrix, dist_coeffs

    def update_maps_if_needed(self, width, height):
        if self.map_size == (width, height):
            return

        self.map1, self.map2 = cv2.initUndistortRectifyMap(
            self.camera_matrix,
            self.dist_coeffs,
            None,
            self.camera_matrix,
            (width, height),
            cv2.CV_16SC2,
        )
        self.map_size = (width, height)
        self.get_logger().info(f"왜곡 보정 맵 생성 완료: {width}x{height}")

    def make_camera_info_msg(self, source_msg, width, height):
        info_msg = CameraInfo()
        info_msg.header = source_msg.header
        info_msg.width = width
        info_msg.height = height
        info_msg.distortion_model = "plumb_bob"
        info_msg.k = self.camera_matrix.reshape(-1).tolist()
        info_msg.d = self.dist_coeffs.reshape(-1).tolist()
        info_msg.r = np.eye(3, dtype=np.float64).reshape(-1).tolist()
        info_msg.p = [
            self.camera_matrix[0, 0],
            self.camera_matrix[0, 1],
            self.camera_matrix[0, 2],
            0.0,
            self.camera_matrix[1, 0],
            self.camera_matrix[1, 1],
            self.camera_matrix[1, 2],
            0.0,
            self.camera_matrix[2, 0],
            self.camera_matrix[2, 1],
            self.camera_matrix[2, 2],
            0.0,
        ]
        return info_msg

    def image_callback(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
        except Exception as exc:
            self.get_logger().error(f"이미지 변환 실패: {exc}")
            return

        height, width = frame.shape[:2]
        self.update_maps_if_needed(width, height)

        undistorted = cv2.remap(frame, self.map1, self.map2, cv2.INTER_LINEAR)

        output_msg = self.bridge.cv2_to_imgmsg(undistorted, encoding="bgr8")
        output_msg.header = msg.header
        self.image_pub.publish(output_msg)
        self.info_pub.publish(self.make_camera_info_msg(msg, width, height))

        if self.show_preview:
            cv2.imshow("Undistorted Camera Topic", undistorted)
            cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    node = CameraUndistortPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node.show_preview:
            cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
