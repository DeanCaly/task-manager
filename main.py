from database import get_connection
from psycopg.rows import dict_row

def main():
        
    """
    ##########################################################
        
    -=-=-=  Trecho do select momentânemanete desativado -=-=-=  
    
    title = input('Digite o título de uma tarefa: ')
    
    connection = get_connection()
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("INSERT INTO tasks(title) VALUES(%s)", (title,))
            connection.commit()
            print('tarefa cadastrada com sucesso')
            
    finally:
       
        connection.close()
    """
    
    #listando as tarefas para o usuário escolher o ID 
    
    connection = get_connection()
    
    try:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("SELECT * FROM tasks")
            tasks = cursor.fetchall()
            
            if not tasks:
                print('Não há tarefas pendentes')
                
            for task in tasks:
                print(f'id: {task["id"]} | Task: {task["title"]} | Completed: {task["completed"]}')
            
            
        #Solicitando o ID 
        
        while True:    
            task_id = input('digite o ID da tarefa da que deseja marcar como concluida: ')
            if task_id.isdigit():
                break
            else:
                print("Digite um ID numérico válido.")
        
        task_id = int(task_id)
        
        with connection.cursor() as cursor:
            cursor.execute("""UPDATE tasks SET 
                           completed=TRUE WHERE id=%s 
                           AND completed=FALSE""", (task_id,))
        
            if cursor.rowcount > 0:
                connection.commit()
                print('Status da tarefa atualizado com sucesso')
            else:
                print('Não foi encontrada nenhuma tarefa com esse número de ID ou A tarefa escolhida já está completa')
                
    finally:
        connection.close()
    
    
        
if __name__ == "__main__":
    main()
    