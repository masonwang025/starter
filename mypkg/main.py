from mypkg.pipeline.setup import load_config


def main() -> None:
    config = load_config()
    print(config)


if __name__ == "__main__":
    main()

