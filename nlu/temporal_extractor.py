import dateparser

class TemporalExtractor:
    def extract(self, text):

        dt = dateparser.parse(text)
        return dt
