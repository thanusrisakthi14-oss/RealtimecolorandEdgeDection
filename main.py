import cv2

def apply_filters(img,f):
    img=img.copy()
    if f == 'r':
        img[:,:,:2]=0
    elif f == 'g':
        img[:,:,[0,2]]=0
    elif f == 'b':
        img[:,:,1:]=0
    elif f == 'Gaussian':
        img=cv2.GaussianBlur(img,(7,7),200)
    elif f == 'Sobel':
        dx=cv2.Sobel(img,cv2.CV_64F,1,0)
        dy=cv2.Sobel(img,cv2.CV_64F,0,1)
        img=cv2.addWeighted(cv2.convertScaleAbs(dx),0.5,cv2.convertScaleAbs(dy),0.5,0)
    elif f == 'Canny':
        img=cv2.Canny(img,100,200)
    return img
def main():
    cap=cv2.VideoCapture(0)
    if not cap.isOpened():
        print('camera error')
        exit()
    f='o'
    print('Keys: \nr=Red, \ng=Green, \nb=Blue, \n1=Gaussian,  \n2=Canny, \n3=Sobel, \nq=quit, \no=Original')
    while True:
        ret,frame=cap.read()
        if not ret:
            break
        out=apply_filters(frame,f)
        cv2.imshow('Filter', out)
        key=cv2.waitKey(1)&0xFF
        if key == ord('r'):
            f='r'
        elif key == ord('g'):
            f='g'
        elif key == ord('b'):
            f='b'
        elif key == ord('1'):
            f='Gaussian'
        elif key == ord('2'):
            f='Canny'
        elif key == ord('3'):
            f='Sobel'
        elif key == ord('o'):
            f = 'o'
        elif key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
main()
