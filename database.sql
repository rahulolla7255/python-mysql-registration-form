create database music;
use music;
create table puni(
  student_id int auto_increment primary key,
  first_name varchar(80) not null,
  last_name varchar(50),
  gender enum('Male','Female','other'),
  mobile_number varchar(15)
  
  
  );
  
  select * from puni;