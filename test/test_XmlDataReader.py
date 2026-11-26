# -*- coding: utf-8 -*-
import pytest

from src.Types import DataType
from src.XmlDataReader import XmlDataReader


class TestXmlDataReader:

    @pytest.fixture()
    def file_and_data_content(self) -> tuple[str, DataType]:
        text = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<students>\n'
            '  <student name="Иванов">\n'
            '    <subject name="Математика">91</subject>\n'
            '    <subject name="Физика">100</subject>\n'
            '  </student>\n'
            '  <student name="Петров">\n'
            '    <subject name="Математика">87</subject>\n'
            '    <subject name="Физика">78</subject>\n'
            '  </student>\n'
            '</students>\n'
        )

        data = {
            "Иванов": [
                ("Математика", 91), ("Физика", 100)
            ],
            "Петров": [
                ("Математика", 87), ("Физика", 78)
            ]
        }
        return text, data

    @pytest.fixture()
    def filepath_and_data(self,
                          file_and_data_content: tuple[str, DataType],
                          tmpdir) -> tuple[str, DataType]:
        p = tmpdir.mkdir("datadir").join("my_data.xml")
        p.write_text(file_and_data_content[0], encoding='utf-8')
        return str(p), file_and_data_content[1]

    def test_read(self, filepath_and_data: tuple[str, DataType]) -> None:
        file_content = XmlDataReader().read(filepath_and_data[0])
        assert file_content == filepath_and_data[1]
