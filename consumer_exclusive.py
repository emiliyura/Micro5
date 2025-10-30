import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672))
channel = connection.channel()

# Создание эксклюзивной очереди (только для этого соединения)
channel.queue_declare(queue='ikbo-11-22_kerimov_exclusive', exclusive=True)

def callback(ch, method, properties, body):
    print(f"RECEIVED: {body.decode()}")

channel.basic_consume(queue='ikbo-11-22_kerimov_exclusive', on_message_callback=callback, auto_ack=True)

print("Waiting for messages...")
channel.start_consuming()