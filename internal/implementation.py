import json

import paho.mqtt.client as mqtt
import pandas as pd

from internal.abstraction import GenerateData, ParseDataSource


# The CSVParser class reads a CSV file, processes the data,
# and yields each row as a dictionary with
# timestamp values converted to ISO format.
class CSVParser(ParseDataSource):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse(self):
        df = pd.read_csv(self.file_path, sep=",")
        df["sts"] = pd.to_datetime(df["sts"])
        df["time_stamp"] = pd.to_datetime(df["time_stamp"])
        # Ensuring data is being sent according to the timestamp
        # Mentioned in sts
        df = df.sort_values(by="sts")
        for _, row in df.iterrows():
            row["sts"] = row["sts"].isoformat()
            row["time_stamp"] = row["time_stamp"].isoformat()
            yield dict(row)


# The `MQTTGenerator` class publishes parsed data to a 
# specified MQTT topic using an MQTT client.
class MQTTGenerator(GenerateData):
    """
    Publishes parsed data to a given MQTT topic.
    """

    def __init__(self, broker_host: str,
                 broker_port: int, topic: str,
                 client_id: str = None):
        self.broker_host = broker_host
        self.broker_port = broker_port
        self.topic = topic
        self.client_id = client_id or "backent-producer"

        # Initialize MQTT client
        self.client = mqtt.Client(client_id=self.client_id, clean_session=True)
        self.client.connect(self.broker_host, self.broker_port)
        self.client.loop_start()  # runs the network loop in background

    def generate(self, data):
        """Publish a single data message to MQTT broker."""
        try:
            # Serialize to JSON
            message = json.dumps(data)
            result = self.client.publish(self.topic, message)

            # Check for publish success
            status = result[0]
            if status == 0:
                print(f"Sent to topic `{self.topic}`: {message}")
            else:
                print(f"Failed to send message to topic {self.topic}")
        except Exception as e:
            print(f"Error publishing message: {e}")

    def close(self):
        """Gracefully disconnect."""
        self.client.loop_stop()
        self.client.disconnect()


class DataPipeline:
    def __init__(self, parser: ParseDataSource, generator: GenerateData):
        self.parser = parser
        self.generator = generator

    def run(self):
        for item in self.parser.parse():
            self.generator.generate(item)
