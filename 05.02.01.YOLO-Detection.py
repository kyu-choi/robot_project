import cv2       # OpenCV 라이브러리 임포트
import numpy as np  # 행렬 연산을 위한 NumPy
import cv2
from ultralytics import YOLO

def edge_detection_pipeline():
    # 1. 웹캠 연결 (0번은 내장 웹캠)
    cap = cv2.VideoCapture(0)

    model = YOLO('yolov8n.pt')
    if not cap.isOpened():
        print("카메라를 열 수 없습니다.")
        return

    cv2.namedWindow('Controls')
    cv2.createTrackbar('Low Threshold', 'Controls', 100, 255, lambda x: None)        
    cv2.createTrackbar('High Threshold', 'Controls', 200, 255, lambda x: None)
    while True:
        # 프레임 읽기
        ret, frame = cap.read()
        if not ret:
            break

        
        # 엣지 검출
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (3, 3), 0)
        low = cv2.getTrackbarPos('Low Threshold', 'Controls')
        high = cv2.getTrackbarPos('High Threshold', 'Controls')
        edges = cv2.Canny(blurred, low, high)

        # 윤곽선 탐지 → 면적 500 초과만 녹색 바운딩 박스
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        results = model.predict(frame, stream=True)
        for r in results:
            annotated_frame = r.plot() # OpenCV호환 배열 반환
            cv2.imshow("YOLOv8 Real-time Inference", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 리소스 해제
    cap.release()
    cv2.destroyAllWindows()

# 실행
edge_detection_pipeline()