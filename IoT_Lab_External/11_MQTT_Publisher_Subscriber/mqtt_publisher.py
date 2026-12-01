import paho.mqtt.publish as publish

temperature = 28.5
humidity = 60.0
message = 'Temperature: ' + str(temperature) + ', Humidity: ' + str(humidity)
publish.single(
    'iot/topic26',
    message,
    hostname='test.mosquitto.org',
    port=1883
)
print('Done')
