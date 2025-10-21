# -*- coding: UTF-8 -*-


_sort_mode = ('min', 'max', 'sum', 'avg', 'median')


class Sorter(object):

    def __init__(self, field, order='desc', mode=None):
        """TODO: Implement this function"""
        self._field = field
        self._order = order
        if mode is not None and mode not in _sort_mode:
            raise ValueError(f"Invalid mode: {mode}. Must be one of {_sort_mode}")
        self._mode = mode

    def build(self):
        """TODO: Implement this function"""
        if self._mode is None:
            return {self._field: self._order}
        else:
            return {self._field: {'order': self._order, 'mode': self._mode}}


class ScriptSorter(object):
    def __init__(self, script, order='desc', type='number', params=None):
        self._order = order
        self._script = script
        self._params = params
        self._type = type

    def build(self):
        script = {'script': self._script, 'type': self._type, 'order': self._order}
        if self._params:
            script['params'] = self._params
        return {'_script': script}


