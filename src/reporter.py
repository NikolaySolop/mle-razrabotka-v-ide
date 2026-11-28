import pandas as pd

class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all

    def show_report(self, df, title = None):
        if title is not None:
            print(title)
        rows, columns = df.shape
        duplicates = df.duplicated()
        
        print(f'''Количество столбцов: {columns}
Количество строк: {rows}
Количество дубликатов: {duplicates.sum()}
Доля дубликатов: {format(duplicates.mean(), self.percent_format)}''')
    
reporter = DataFrameReporter()

import pandas as pd

data = pd.read_csv('payments.csv')

reporter.show_report(data)