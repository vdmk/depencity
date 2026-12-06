def main(items, old, stop):
    value = old
    for item in items:
        if item:
            break
    else:
        value = completed
    return value


def nested_break(items, old, stop):
    value = old
    for item in items:
        if stop:
            if item:
                break
    else:
        value = completed
    return value


def terminating_else(items, old):
    value = old
    for item in items:
        if item:
            break
    else:
        return completed
    return value


def while_else(flag, old):
    value = old
    while flag:
        if should_stop:
            if nested_stop:
                break
        flag = False
    else:
        value = exhausted
    return value


def break_and_rejoin(items):
    for item in items:
        if stop(item):
            break
        process(item)
    else:
        exhausted()
    finish()


async def nested_loops(groups):
    for group in groups:
        async for item in group:
            if skip_group(item):
                break
        else:
            if stop(group):
                break
        complete_group()
    else:
        exhausted()
    finish()


def overridden_break(items):
    for item in items:
        try:
            if stop(item):
                break
        finally:
            continue
    else:
        exhausted()
