class LargeFileReader:
    def __init__(self, filepath):
        self.filepath = filepath

    def lines(self):
        with open(self.filepath, 'r', encoding='utf-8') as f:
            for line in f:
                yield line

    def pages(self, page_size=1000):
        with open(self.filepath, 'r', encoding='utf-8') as f:
            page = []
            for line in f:
                page.append(line)
                if len(page) == page_size:
                    yield page
                    page = []
            if page:
                yield page