import cv2

img = cv2.imread("image.jpg")

if img is None:
    print("Erreur : image introuvable !")
else:
    cv2.imshow("Cat", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
