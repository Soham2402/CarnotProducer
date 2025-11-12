from internal.implementation import CSVParser, DataPipeline, MQTTGenerator


def main():
    parser = CSVParser("raw_data.csv")
    # Ideally get these from envioronment and a builder
    generator = MQTTGenerator(
        broker_host="localhost",
        broker_port=1883,
        topic="devices/location"
    )

    pipeline = DataPipeline(parser, generator)
    pipeline.run()

    generator.close()


if __name__ == "__main__":
    main()
