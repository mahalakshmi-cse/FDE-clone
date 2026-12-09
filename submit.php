<?php
include 'db_connect.php';

if ($_SERVER["REQUEST_METHOD"] == "POST") {
  $fullname = $_POST['fullname'];
  $email = $_POST['email'];
  $phone = $_POST['phone'];
  $age = $_POST['age'];
  $gender = $_POST['gender'];
  $course = $_POST['course'];

  $sql = "INSERT INTO students (fullname, email, phone, age, gender, course)
          VALUES ('$fullname', '$email', '$phone', '$age', '$gender', '$course')";

  if ($conn->query($sql) === TRUE) {
    echo "<p style='color:green; text-align:center;'>Student information saved successfully!</p>";
    echo "<p style='text-align:center;'><a href='index.html'>Go Back</a></p>";
  } else {
    echo "<p style='color:red; text-align:center;'>Error: " . $conn->error . "</p>";
  }

  $conn->close();
}
?>
