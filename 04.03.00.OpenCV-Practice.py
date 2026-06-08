import cv2       # OpenCV 라이브러리 임포트
import numpy as np  # 행렬 연산을 위한 NumPy

def edge_detection_pipeline():
    # 1. 웹캠 연결 (0번은 내장 웹캠)
    cap = cv2.VideoCapture(0)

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
        result = frame.copy()
        for cnt in contours:
            if cv2.contourArea(cnt) > 500:
                x, y, w, h = cv2.boundingRect(cnt)
                cv2.rectangle(result, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow('Controls', edges)
        cv2.imshow('Original Video', result)

        # 'q' 키를 누르면 종료 (25ms 대기)
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break

    # 리소스 해제
    cap.release()
    cv2.destroyAllWindows()

# 실행
edge_detection_pipeline()