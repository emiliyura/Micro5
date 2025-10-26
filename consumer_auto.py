import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672))
channel = connection.channel()

# При подключении очередь создаётся, а после отключения — удаляется
channel.queue_declare(queue='ikbo-11-22_kerimov_auto', auto_delete=True)

def callback(ch, method, properties, body):
    print(f"RECEIVED: {body.decode()}")

channel.basic_consume(queue='ikbo-11-22_kerimov_auto', on_message_callback=callback, auto_ack=True)

print("Waiting for messages...")
channel.start_consuming()


