import pika, sys

# Сообщение из аргументов командной строки
message = ' '.join(sys.argv[1:]) or 'test-'
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Объявляем обменник типа topic
exchange_name = 'tasks_topic'
channel.exchange_declare(exchange=exchange_name, exchange_type='topic', durable=True)

# Отправляем сообщение с ключом маршрутизации
routing_key = 'task.general'
channel.basic_publish(
    exchange=exchange_name,
    routing_key=routing_key,
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE
    )
)

print(f"SENT: '{message}' with key '{routing_key}'")
connection.close()


