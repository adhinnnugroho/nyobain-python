import cv2

def main():
    cam_index = 0
    cap = cv2.VideoCapture(cam_index)

    if not cap.isOpened():
        print("tidak bisa membuka camera dengan index {cam_index}")
        return 
    
    print('tekan q untuk exit')
    while True:
        ret, frame = cap.read()
        if not ret: 
            print("ERROR: Gagal membaca frame dari kamera.")
            break

        cv2.imshow("Camera (press 'q' to quit)", frame)

        if cv2.waitKey(1) & 0xFF  == ord("q"): 
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__": 
    main()