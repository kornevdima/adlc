"""What a subcommand returns: an exit code, the data for --json and the text for a person."""


class Out:
    def __init__(self, code, data, lines):
        self.code = code          # 0 success, 1 a finding, 2 bad input
        self.data = data          # one JSON object
        self.lines = lines        # plain text, one entry per line

    @property
    def text(self):
        return "\n".join(self.lines)
