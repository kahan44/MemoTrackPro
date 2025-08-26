import cv2
import easyocr

def scan_plate():
    haarcascade = r"C:\Users\Kahan\OneDrive\VS Code\SY\SEM - III\Project\Python-Individual\memo\haarcascade_russian_plate_number.xml"

    cap = cv2.VideoCapture(0)

    cap.set(3, 640)  # width
    cap.set(4, 480)  # height

    min_area = 500

    # Load the Haar Cascade
    plate_cascade = cv2.CascadeClassifier(haarcascade)

    while True:
        success, img = cap.read()
        if not success:
            break

        img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        plates = plate_cascade.detectMultiScale(img_gray, 1.1, 4)

        for (x, y, w, h) in plates:
            area = w * h

            if area > min_area:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(img, "Number Plate", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 0, 255), 2)

                img_roi = img[y: y + h, x: x + w]
                cv2.imshow("ROI", img_roi)

        # Display the main window
        cv2.imshow("Result", img)

        # Wait for key press
        key = cv2.waitKey(1)

        if key & 0xFF == ord('s'):  # Save ROI on 's' key press
            cv2.imwrite(r"C:\Users\Kahan\OneDrive\VS Code\SY\SEM - III\Project\Python-Individual\memo\plates\plate" + ".jpg", img_roi)
            cv2.rectangle(img, (0, 200), (640, 300), (0, 255, 0), cv2.FILLED)
            cv2.putText(img, "Plate Saved", (150, 265), cv2.FONT_HERSHEY_COMPLEX_SMALL, 2, (0, 0, 255), 2)
            cv2.imshow("Results", img)
            cv2.waitKey(500)
            cap.release()
            cv2.destroyAllWindows()


    reader = easyocr.Reader(['en'])
    output = reader.readtext(r'C:\Users\Kahan\OneDrive\VS Code\SY\SEM - III\Project\Python-Individual\memo\plates\plate.jpg')
    output = output[0][1]
    plate = ''
    for i in output:
        if i == ' ':
            continue
        plate+=i

    if plate[:2] == '6J':
        plate = 'GJ'+plate[2:]
    elif plate[:2] == 'HH':
        plate = 'MH'+plate[2:]

    return plate