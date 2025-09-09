<div class="wrap">
  <h1>Real-Time Object Detection System</h1>

  <h2>Project Overview</h2>
  <p>
    This project is a <strong>Real-Time Object Detection System</strong> built with 
    <strong>Django, YOLOv8, and OpenCV</strong>. It can detect and classify multiple objects 
    from images or live video streams with high accuracy. The system also stores detection details 
    in a database and provides a user-friendly web interface.
  </p>

  <h2>Purpose</h2>
  <p>
    The purpose of this project is to enable real-time detection and recognition of objects 
    for real-world applications such as:
  </p>
  <ul>
    <li>Smart surveillance</li>
    <li>Traffic monitoring</li>
    <li>Autonomous systems</li>
    <li>Industrial automation</li>
  </ul>

  <h2>Features</h2>
  <ul>
    <li>Real-time object detection using YOLOv8</li>
    <li>Django-powered web interface</li>
    <li>Detection results saved in database</li>
    <li>Supports live webcam and image input</li>
    <li>Displays bounding boxes, labels, and confidence scores</li>
  </ul>

  <h2>Tech Stack</h2>
  <ul>
    <li><strong>Backend:</strong> Django, Python</li>
    <li><strong>Frontend:</strong> HTML, CSS, JavaScript</li>
    <li><strong>Computer Vision:</strong> OpenCV, YOLOv8</li>
    <li><strong>Database:</strong> MySQL / SQLite</li>
  </ul>

  <h2>Installation & Setup</h2>
  <ol>
  <li>Install Python 3.8+ on your system and verify:<br>
      <code>python --version</code>
  </li>
  <li>Create and activate a virtual environment (optional but recommended):<br>
      <code>python -m venv venv</code><br>
      <code>source venv/bin/activate  <!-- Linux/Mac --> </code><br>
      <code>venv\Scripts\activate   <!-- Windows --> </code>
  </li>
  <li>Install required dependencies:<br>
      <code>pip install -r requirements.txt</code>
  </li>
  <li>Setup MySQL database:<br>
      <code>CREATE DATABASE myobjdb;</code><br>
      <strong>Create tables:</strong>
      <code>
        CREATE TABLE mytable (id INT AUTO_INCREMENT PRIMARY KEY, fullname VARCHAR(100), email VARCHAR(100), password VARCHAR(100), phone VARCHAR(15), dob DATE);<br>
        CREATE TABLE detectiondetails (id INT AUTO_INCREMENT PRIMARY KEY, detected_object VARCHAR(100), detection_date DATE, detection_time TIME);
      </code>
  </li>
  <li>Update database credentials in the Django code (host, user, password, database).</li>
  <li>Run Django server:<br>
      <code>python manage.py runserver</code>
  </li>
  <li>Open your browser and go to:<br>
      <code>http://127.0.0.1:8000/</code>
  </li>
  <li>Start real-time object detection via "Live Detection" page. Press <code>q</code> to stop webcam detection.</li>
</ol>

  <h2>📊 Usage</h2>
  <p>
    Upload an image or enable the webcam to detect objects. The system will 
    highlight detected objects with bounding boxes, labels, and timestamps. 
    Detection results are also saved in the database for later viewing.
  </p>

  <h2>📸 Screenshots</h2>
  <p>(Add screenshots or demo images of detection results here)</p>

  <h2>🔮 Future Scope</h2>
  <ul>
    <li>Cloud deployment for scalability</li>
    <li>Support for multiple cameras</li>
    <li>Integration with advanced deep learning models</li>
  </ul>

  <h2>🤝 Contributing</h2>
  <p>
    Contributions are welcome! Fork this repository, create a branch, 
    commit your changes, and submit a pull request.
  </p>

  <h2>📜 License</h2>
  <p>This project is licensed under the <strong>MIT License</strong>.</p>
</div>
