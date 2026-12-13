from database import get_connection
from psycopg.rows import dict_row

def main():
    connection = get_connection()
    
    try:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute('SELECT * FROM tasks')
            tasks = cursor.fetchall()
            
            for task in tasks:
                print(f'id: {task["id"]} | Task: {task["title"]} | Completed: {task["completed"]}')
                
    finally:
        connection.close()
        
        
        
if __name__ == "__main__":
    main()
    