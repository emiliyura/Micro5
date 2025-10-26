import pika

# Подключение к брокеру
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672))
channel = connection.channel()

# Создаем автоудаляемую очередь
channel.queue_declare(queue='ikbo-11-22_kerimov_auto', auto_delete=True)

# Отправляем сообщение
channel.basic_publish(
    exchange='',
    routing_key='ikbo-11-22_kerimov_auto',
    body='Привет из автоудаляемой очереди!'
)

print("SENT: Привет из автоудаляемой очереди!")
connection.close()
