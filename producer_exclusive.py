import pika

# Подключение к брокеру
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672))
channel = connection.channel()

# Создаем эксклюзивную очередь
channel.queue_declare(queue='ikbo-11-22_kerimov_exclusive', exclusive=True)

# Отправляем сообщение
channel.basic_publish(
    exchange='',
    routing_key='ikbo-11-22_kerimov_exclusive',
    body='Привет из эксклюзивной очереди!'
)

print("SENT: Привет из эксклюзивной очереди!")
connection.close()