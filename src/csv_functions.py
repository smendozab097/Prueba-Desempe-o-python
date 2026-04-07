import csv
import os

# ------- Function save_csv -------

def save_csv(tasks, path, header=True):

    # validate task empty
    if not tasks:
        print("Error: Tasks is empty. There's nothing to save.")
        return

    try:
        # Create directory/path
        directory = os.path.dirname(path) #os.path.dirname devuelve la parte del directory de la path, si es una path sin directory devuelve cadena vacía
        if directory and not os.path.exists(directory): # Si hay un directory especificado y no existe, lo crea
            os.makedirs(directory, exist_ok=True)
        
        with open(path, mode='w', newline='', encoding='utf-8') as archivo: 
            #w=modo escritura (sobrescribe si el archivo existe), newline='' para evitar líneas en blanco adicionales, utf-8 para evitar problemas de codificación, with open para asegurar cierre del archivo
            fields = ['id','title', 'description', 'priority', 'status']
            writer = csv.DictWriter(archivo, fieldnames=fields)
            
            if header:
                writer.writeheader()
            
            for t in tasks:
                writer.writerow({
                    'id': t['id'],
                    'title': t['title'],
                    'description': t['description'],
                    'priority': t['priority'],
                    'status': t['status']
                })
        print(f"Task saved successfully in: {path}")
    except PermissionError:
        print(f"Error: You do not have permission to write to '{path}'. Please verify that the file is not open.")
    except Exception as e:
        print(f"An error occurred while saving.: {e}")


# ------- Function load_csv -------

def load_csv(path):

    loaded_task = []
    invalid_rows = 0
    
    try:
        with open(path, mode='r', encoding='utf-8') as archivo: #r=modo lectura, utf-8 para evitar problemas de codificación, with open para asegurar cierre del archivo
            reader = csv.DictReader(archivo)
            
            # Validate header
            if not reader.fieldnames or set(['id','title', 'description', 'priority', 'status']) > set(reader.fieldnames):
                print("Error: The file does not have a valid header format (id, title, description, priority, status).")
                return None, 0

            for fila in reader:
                try:
                    # Validate 5 columns
                    if len(fila) != 5:
                        raise ValueError("Incorrect number of columns")
                    
                    id = fila['id'].strip()
                    title = fila['title'].strip().lower()
                    description = fila['description'].strip().lower()
                    priority = fila['priority'].strip()
                    status = fila['status'].strip()
                    
                    
                    loaded_task.append({
                        "id": id,
                        "title": title,
                        "description": description,
                        "priority": priority,
                        "status": status
                    })
                except (ValueError, TypeError, KeyError):
                    invalid_rows += 1
                    
        return loaded_task, invalid_rows

    except FileNotFoundError:
        print(f"Error: the file '{path}' does not exist.")
    except UnicodeDecodeError:
        print(f"Error: Encoding problem when reading the file.")
    except Exception as e:
        print(f"Generic error loading: {e}")
    
    return None, invalid_rows
  