# Marks a key as deleted in a layer, because the layers below may still have it.
DELETED = object()


class Store:
    """A store made of layers.

    The first layer holds the content outside of transactions. Every open
    transaction adds one layer with only its own changes. The topmost layer
    that knows a key decides about it.
    """

    def __init__(self):
        self._layers = [{}]

    def set(self, key, value):
        self._layers[-1][key] = value

    def delete(self, key):
        self._layers[-1][key] = DELETED

    def get(self, key):
        # Search from the innermost transaction outwards.
        for layer in reversed(self._layers):
            if key in layer:
                return None if layer[key] is DELETED else layer[key]
        return None

    def count(self, value):
        # A key can be in several layers, so collect the keys first and count
        # each of them once.
        keys = {key for layer in self._layers for key in layer}
        return sum(1 for key in keys if self.get(key) == value)

    def begin(self):
        self._layers.append({})

    def commit(self):
        changes = self._close()
        # Newer changes win over those of the layer below.
        for key, value in changes.items():
            if value is DELETED:
                # The key is gone, so there is no need to keep a mark for it.
                self._layers[-1].pop(key, None)
            else:
                self._layers[-1][key] = value

    def rollback(self):
        # The changes exist only in this layer, so dropping it undoes them.
        self._close()

    def _close(self):
        # The first layer is not a transaction and always stays.
        if len(self._layers) == 1:
            raise RuntimeError("no open transaction")
        return self._layers.pop()
