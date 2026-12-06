def main(items, seed):
    x = seed
    for item in items:
        x = 1
    return x


def for_with_break(items, seed):
    value = seed
    for item in items:
        value = item
        if item:
            break
    return value


def while_with_break(flag, seed):
    value = seed
    while flag:
        value = next_value
        if should_stop:
            break
        flag = False
    return value


def guarded_continue(items, seed):
    value = seed
    for item in items:
        if item is None:
            continue
        value = item
    return value


def for_carried_binding(items, initial, replacement):
    value = initial
    for item in items:
        consume(value)
        value = replacement
    return value


def while_carried_binding(initial, replacement):
    value = initial
    while ready(value):
        consume(value)
        value = replacement
    return value


def positive(items, result):
    for item in items:
        if item.kind == 1:
            result[item.path()] = item


def implicit(items, result):
    for item in items:
        if item.kind != 1:
            continue
        result[item.path()] = item


def explicit(items, result):
    for item in items:
        if item.kind != 1:
            continue
        else:
            result[item.path()] = item


def nested(items):
    for item in items:
        if a(item):
            if b(item):
                continue
            prepare(item)
        use(item)


def loop_boundary(groups):
    for items in groups:
        for item in items:
            if skip(item):
                continue
            use(item)
        finish(items)


def rejoin(flag):
    if flag:
        prepare()
    use()


def return_guard(flag):
    if flag:
        return
    use()


def loop_return(items):
    for item in items:
        if stop(item):
            return
        use(item)
    finish()


def managed_exits(items, manager):
    for item in items:
        if skip(item):
            with manager:
                continue
        if stop(item):
            with manager:
                break
        use(item)
    else:
        finish()


def handled_continue(items):
    for item in items:
        try:
            if skip(item):
                continue
        except ValueError:
            recover()
        finally:
            cleanup()
        use(item)
    finish()


def handled_break(items):
    for item in items:
        try:
            if stop(item):
                break
        except ValueError:
            recover()
        finally:
            cleanup()
        use(item)
    finish()


def handled_two_continues(items):
    for item in items:
        try:
            if skip(item):
                continue
            else:
                continue
        except ValueError:
            recover()
        use(item)


def loop_exits_in_handler_and_else(items):
    for item in items:
        try:
            prepare(item)
        except ValueError:
            if stop(item):
                break
        else:
            if done(item):
                continue
        finally:
            cleanup()
        use(item)
