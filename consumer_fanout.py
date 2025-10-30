import pika
from time import sleep

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

exchange_name = 'tasks_fanout'
channel.exchange_declare(exchange=exchange_name, exchange_type='fanout', durable=True)

# Создаем устойчивую очередь и связываем её с обменником
queue = channel.queue_declare(queue='ikbo-11-22_kerimov_fanout', durable=True)
queue_name = queue.method.queue
channel.queue_bind(exchange=exchange_name, queue=queue_name)

channel.basic_qos(prefetch_count=1)

def callback(ch, method, properties, body):
    text = body.decode()
    print(f'RECEIVED: {text}')
    delay = text.count('#')  # Используем символ '#' для обозначения времени сна
    sleep(delay)
    print('INFO: Done')
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(queue=queue_name, on_message_callback=callback)
print("Waiting for messages...")
channel.start_consuming()