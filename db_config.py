import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2gUiTCQB6Q3b86c.root",
        password="6iWWMQJ6SSQKhA2f",
        database="student_task_manager",
        port=4000
    )

    return connection