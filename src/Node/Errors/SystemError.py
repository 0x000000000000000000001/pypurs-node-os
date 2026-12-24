# pypurs: raw
import errno as _errno


def getSystemErrorName(err_no):
    return _errno.errorcode.get(abs(err_no), f"UNKNOWN_{err_no}")


def getField(field, err):
    if isinstance(err, dict):
        return err.get(field)
    return getattr(err, field, None)


def getNullableField(field, err):
    val = getField(field, err)
    return val if val else None
