from typing import Optional, Any, List, Iterable, Dict
from openpyxl import load_workbook

class ExcelManager:
    def __init__(self, filepath: Optional[str] = None):
        if filepath != None:
            self.filepath = filepath

    def load_workbook(self, filepath: str) -> object:
        try:
            wb = load_workbook(filename=filepath)
            return wb
        except Exception as e:
            print("load file failed .. ")
            raise

    def read_columns(self, column: str, sheet_name: str) -> List[str]:
            sheet = self.load_workbook(self.filepath)[sheet_name]
            column_cell = sheet[column]
            raw_data = []
            for cell in column_cell:
                print(cell.value)
                if cell.value is not None and str(cell.value).strip() != "":
                    raw_data.append(cell.value)
            
            return raw_data


    #region TODO 

    def create_new_workbook(self) -> None:
        pass

    def get_sheet(self, sheet_name: str) -> object:
        pass

    def create_sheet(self, sheet_name: str) -> object:
        pass

    def set_active_sheet(self, sheet_name: str) -> None:
        pass

    def write_cell(self, row: int, col: int, value: Any, sheet_name: Optional[str] = None) -> None:
        pass

    def write_row(self, row: int, data_list: List[Any], start_col: int = 1, sheet_name: Optional[str] = None) -> None:
        pass
    
    def write_data_block(self, start_row: int, start_col: int, data: Iterable[Iterable[Any]], sheet_name: Optional[str] = None) -> None:
        pass

    def add_hyperlink(self, row: int, col: int, url: str, display_text: Optional[str] = None) -> None:
        pass
    
  
    def read_cell(self, row: int, col: int, sheet_name: Optional[str] = None) -> Any:
        pass

    def read_row(self, row: int, sheet_name: Optional[str] = None) -> List[Any]:
        pass
    
    def read_data_block(self, start_row: int, start_col: int, end_row: int, end_col: int, sheet_name: Optional[str] = None) -> List[List[Any]]:
        pass

    def set_cell_style(self, row: int, col: int, style_config: Dict[str, Any], sheet_name: Optional[str] = None) -> None:
        pass

    def merge_cells(self, start_row: int, start_col: int, end_row: int, end_col: int, sheet_name: Optional[str] = None) -> None:
        pass

    def auto_fit_columns(self, sheet_name: Optional[str] = None) -> None:
        pass

    def save_workbook(self, filepath: str) -> None:
        pass
    #endregion
    