class User:
    def __init__(self, username: str, name: str | None = None, link: str | None = None):
        self._username = username
        self._name = name
        self._link = link
    
    @property
    def username(self):
        return self._username

    @property
    def name(self):
        if self._name == None:
            return "_NA_name"
        else:
            return self._name

    @property
    def link(self):
        if self._link == None:
            return "_NA_link"
        else:
            return self._link

    @username.setter
    def username(self, username: str):
        self._username = username