import pika, sys

# Сообщение из аргументов командной строки
message = ' '.join(sys.argv[1:]) or 'test#'
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Объявляем обменник типа fanout
exchange_name = 'tasks_fanout'
channel.exchange_declare(exchange=exchange_name, exchange_type='fanout', durable=True)

# Отправляем сообщение (для fanout routing_key игнорируется)
channel.basic_publish(
    exchange=exchange_name,
    routing_key='',  # Для fanout exchange routing_key игнорируется
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE  # Сообщения сохраняются при перезапуске
    )
)

print(f"SENT: '{message}'")
connection.close()