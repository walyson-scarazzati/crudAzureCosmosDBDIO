from azure.cosmos import CosmosClient, PartitionKey, exceptions
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.getenv("COSMOS_URL")
KEY = os.getenv("COSMOS_KEY")
DATABASE_NAME = os.getenv("COSMOS_DATABASE_NAME")
CONTAINER_NAME = os.getenv("COSMOS_CONTAINER_NAME")

client = CosmosClient(URL, KEY)

# Criar um banco de dados
def create_database():
    database = None
    try:
        database = client.create_database(DATABASE_NAME)
        print(f"O banco de dados '{database.id}' foi criado com sucesso.")
    except exceptions.CosmosResourceExistsError:
        database = client.get_database_client(DATABASE_NAME)
        print(f"O banco de dados '{DATABASE_NAME}' já existe.")

    return database

# Criar um contêiner
def create_container(database):

    try:
        container = database.create_container(id=CONTAINER_NAME, partition_key=PartitionKey(path="/id"))
        print(f"O container '{container.id}' foi criado com sucesso.")
    except exceptions.CosmosResourceExistsError:
        container = database.get_container_client(CONTAINER_NAME)
        print(f"O container '{CONTAINER_NAME}' já existe.")

    return container

    # criar item no contêiner
def create_item(container, item):

    container.create_item(body=item)
    print("Item criado com sucesso!")

def update_item(container, item_id, updated_fields):
    item = container.read_item(item=item_id, partition_key=item_id)
    for key, value in updated_fields.items():
        item[key] = value
    container.replace_item(item=item, body=item)
    print("Item atualizado com sucesso!")

def delete_item(container, item_id):
    container.delete_item(item=item_id, partition_key=item_id)
    print("Item deletado com sucesso!")

# Ler todos os itens do contêiner
def read_items(container):
    items = container.read_all_items()
    for item in items:
        print(item)

# Ler um item específico pelo id e partition key
def read_item(container, item_id):
    item = container.read_item(item=item_id, partition_key="1")
    print(item)


if __name__ == "__main__":
    database = create_database()
    container = create_container(database)

item = {
        "id": "3",
        "ProductID": "1",
        "ProductName": "Harry Potter e a Câmara Secreta",
        "author": "J.K. Rowling",
        "price": 12.90
    }

#create_item(container, item)
#update_item(container, "2", {"price": 19.90})
#delete_item(container, "1")
#read_items(container)
read_item(container, "2")