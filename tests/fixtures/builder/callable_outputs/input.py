async def worker(value):
    await discard(value)
    await discard_again(value)
    return 1


async def caller(value):
    await worker(value)
    return await worker(value)


def values(value):
    yield value


def consume():
    return values(1)


def validate(value, failure):
    if value is None:
        raise failure
    return value


def main(value, failure):
    return validate(value, failure)
