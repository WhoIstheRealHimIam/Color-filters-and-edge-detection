import cv2
import numpy as np

def apply_filter(image, filter_type):
    filtered_image = image.copy()

    if filter_type == "red_tint":
        FLI[:, :, 1] = 0  
        FLI[:, :, 0] = 0  
    elif filter_type == "green_tint":
        FLI[:, :, 0] = 0  
        FLI[:, :, 2] = 0  
    elif filter_type == "blue_tint":
        FLI[:, :, 1] = 0  
        FLI[:, :, 2] = 0  
    elif filter_type == "sobel":
        GI = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(GI, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(GI, cv2.CV_64F, 0, 1, ksize=3)
        combined_sobel = cv2.bitwise_or(sobelx.astype('uint8'), sobely.astype('uint8'))
        FLI = cv2.cvtColor(combined_sobel, cv2.COLOR_GRAY2BGR)
    elif filter_type == "canny":
        GI = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(GI, 100, 200)
        FLI = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    return filtered_image



image_path = 'example.jpg'  
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found.")
else:
    filter_type = "original"  
    print("Press keys to interact")
    print("r - red Tint")
    print("g - green tint")
    print("b - blue tint")
    print("s - sobel edge Detection")
    print("c - canny edge Detection")
    print("q - quit")

    while True:
        
        FLI = apply_filter(image, filter_type)
        cv2.imshow("filtered Image: ", FLI)

       
        key = cv2.waitKey(0) & 0xFF

        
        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('g'):
            filter_type = "green_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord('s'):
            filter_type = "sobel"
        elif key == ord('c'):
            filter_type = "canny"
        elif key == ord('q'):
            print("exiting....")
            break
        else:
            print("Invalid key. Use the keys listen above.")

    cv2.destroyAllWindows()
