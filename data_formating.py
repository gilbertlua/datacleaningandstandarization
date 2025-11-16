from datetime import datetime
from dateutil.parser import parse, ParserError
from typing import List, Optional
class DataFormating:
    def __init__(self):
        print("thanks")

    def date_formating(self, datetime_strings: List[str], target: str 
        ) -> List[Optional[str]]:
        normalized_datetimes = []
        for dt_str in datetime_strings:
            try:
                dt_object = datetime = parse(dt_str, fuzzy=False)
                normalized_str:str = dt_object.strftime(target)
                normalized_datetimes.append(normalized_str)

            except ParserError:
                normalized_datetimes.append(None)
            except Exception as e:
                normalized_datetimes.append(None)

        # Return all date time that has been formatted
        return normalized_datetimes
            
        
    def case_formating(self):
        pass
    def format_duplication(self):
        pass
    def data_restructuring():
        pass