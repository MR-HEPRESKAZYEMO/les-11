import cv2
image_path = 'image.jpg'
cate_face_cascade = cv2.CascadeClassifier('haarcascade_frontalcatface_extended.xml')
image = cv2.imread(image_path)
cate_face = cate_face_cascade.detectMultiScale(image)
print(cate_face)
cv2.imshow("Cat", image)
cv2.waitKey()