from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template import RequestContext
import pymysql
objdb=pymysql.connect(host="localhost",user="root",password="root",database="myobjdb")
from datetime import date
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from datetime import date
import time
import cv2
from ultralytics import YOLO
import numpy as np  # Make sure this line is included
from django.conf import settings
import random


def index(request):
    return render(request,"index.html")

def about(request):
    return render(request, "about.html")

def detection(request):
    # Fetch the latest detection details from the database to display on the page
    cursor = objdb.cursor()
    cursor.execute("SELECT * FROM detectiondetails ORDER BY id DESC")  # Fetch the latest data
    detection_details = cursor.fetchall()  # Get all the results

    # Pass the data to the template
    return render(request, "detection.html", {"detection_details": detection_details})


def team(request):
    return render(request,"team.html")

#login page start
def login(request):
    return render(request,"login.html")

def dologin(request):
    email=request.POST.get('email')
    password=request.POST.get('password')
    email=email.strip()
    password=password.strip()

    sql="select * from mytable";
    c1=objdb.cursor()
    c1.execute(sql)
    rows=c1.fetchall()
    ispresent=False
    for x in rows:
        print(x)
        if(email.strip()==x[2] and password.strip()==x[3]):
            ispresent=True
            break
    if (ispresent):
        return render(request,"home.html")
    else:
        return render(request,"invalid.html")
    
def livedetection(request):
    return render(request,"livedetection.html")

def home(request):
    return render(request,"home.html")

def startdetection(request):
    # Load YOLOv8 model (you can change the model size like yolov8n.pt, yolov8s.pt, etc.)
    model = YOLO('yolov8n.pt')

    # Open the webcam (0 for default webcam, 1 for second webcam, etc.)
    cap = cv2.VideoCapture(0)

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        if not ret:
            break
    
        # Perform inference (object detection) on the current frame
        results = model(frame)  # Run the model on the current frame
        
        # Extract predictions (the model outputs a list of results)
        predictions = results[0]  # Access the first (and usually the only) result
        
        # Get the labels (names of the classes), boxes, and confidences from predictions
        labels = predictions.names  # Class names from the result
        boxes = predictions.boxes  # Bounding boxes (Boxes object)
        confidences = boxes.conf  # Confidence scores for each detection
        class_ids = boxes.cls  # Class IDs for detected objects
    
        # Convert boxes to numpy array (for easy access)
        boxes = boxes.xywh.cpu().numpy()  # Bounding boxes in xywh format (center_x, center_y, width, height)
        
        # Get current timestamp (for both date and time)
        detection_date = time.strftime('%Y-%m-%d', time.localtime())  # e.g., 2024-11-08
        detection_time = time.strftime('%H:%M:%S', time.localtime())  # e.g., 14:35:23

        # Draw bounding boxes, labels, and timestamps on the frame
        for box, conf, class_id in zip(boxes, confidences, class_ids):
            x_center, y_center, width, height = box
            x1, y1 = int(x_center - width / 2), int(y_center - height / 2)
            x2, y2 = int(x_center + width / 2), int(y_center + height / 2)
            label = f"{labels[int(class_id)]}: {conf:.2f}"

            # Draw the rectangle and label
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # Insert detection details into the database
            detected_object = labels[int(class_id)]  # Name of the detected object (e.g., 'person')
            insert_detection_details(detected_object, detection_date, detection_time)
        
            # Add timestamp to the frame
            cv2.putText(frame, f"Time: {detection_time}", (x1, y2 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Show the frame with detections
        cv2.imshow('Real-time Object Detection', frame)

        # Break loop on pressing 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the video capture object
    cap.release()
    cv2.destroyAllWindows()
    # Fetch the latest detection details from the database to display on the page
    cursor = objdb.cursor()
    cursor.execute("SELECT * FROM detectiondetails ORDER BY id DESC")  # Fetch the latest data
    detection_details = cursor.fetchall()  # Get all the results

    # Pass the data to the template
    return render(request, "detection.html", {"detection_details": detection_details})


def insert_detection_details(detected_object, detection_date, detection_time):
    try:
        # Create a cursor object to interact with the database
        cursor = objdb.cursor()

        # SQL query to insert the detection details into the table
        sql = """
        INSERT INTO detectiondetails (detected_object, detection_date, detection_time)
        VALUES (%s, %s, %s)
        """
        # Execute the query with the detection details
        cursor.execute(sql, (detected_object, detection_date, detection_time))

        # Commit the transaction to save the changes
        objdb.commit()
    except Exception as e:
        # Handle any errors during the insert operation
        print(f"Error inserting detection details: {e}")
        objdb.rollback()


def registration(request):
    return render(request,"registration.html")

def register(request):
    fullname=request.POST.get('fullname')
    email=request.POST.get('email')
    password=request.POST.get('password')
    phone=request.POST.get('phone')
    dob=request.POST.get('dob')
    sql="INSERT INTO mytable(fullname,email,password,phone,dob) VALUES (%s,%s,%s,%s,%s)";
    values=(fullname,email,password,phone,dob)
    cur=objdb.cursor()
    cur.execute(sql,values)
    objdb.commit()

    return render(request,"register.html")

    # Function to handle logout
def logout(request):
    try:
        del request.session['email']  # Remove the email from session
    except KeyError:
        pass  # In case the user wasn't logged in yet.
    
    return render(request,"login.html")  # Redirect the user to the login page

