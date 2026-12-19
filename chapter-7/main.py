from radio_api import get_channels


def main():
    channels = get_channels()

    print("Sveriges Radio Channels")
    print("----------------------")

    for channel in channels:
        print(f'{channel["id"]} - {channel["name"]}')

    print("Total channels:", len(channels))


if __name__ == "__main__":
    main()
