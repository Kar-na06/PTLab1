# -*- coding: utf-8 -*-
from src.Types import DataType
from src.CalcRating import CalcRating
import pytest

RatingsType = dict[str, float]


class TestCalcRating:

    @pytest.fixture()
    def input_data(self) -> tuple[DataType, RatingsType]:
        data: DataType = {
            "Иванов": [
                ("Математика", 80),
                ("Физика", 76),
                ("Информатика", 100)
            ],

            "Петров": [
                ("Математика", 61),
                ("Физика", 80),
                ("Информатика", 78),
                ("Химия", 97)
            ]
        }

        rating_scores: RatingsType = {
            "Иванов": 85.3333,
            "Петров": 79.0000
        }

        return data, rating_scores

    def test_init_calc_rating(self,
                              input_data: tuple[DataType,
                                                RatingsType]) -> None:
        calc_rating = CalcRating(input_data[0])
        assert input_data[0] == calc_rating.data

    def test_calc(self, input_data: tuple[DataType, RatingsType]) -> None:
        rating = CalcRating(input_data[0]).calc()
        for student in rating.keys():
            rating_score = rating[student]
            assert pytest.approx(rating_score,
                                 abs=0.001) == input_data[1][student]

    def test_students_in_first_quartile(self) -> None:
        data: DataType = {
            "s1": [("m", 50)],
            "s2": [("m", 60)],
            "s3": [("m", 70)],
            "s4": [("m", 80)],
            "s5": [("m", 90)],
        }
        calc_rating = CalcRating(data)
        calc_rating.calc()
        # Q1 of [50, 60, 70, 80, 90] == 60
        assert pytest.approx(calc_rating.first_quartile()) == 60
        assert set(calc_rating.students_in_first_quartile()) == {"s1", "s2"}
