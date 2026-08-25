import unittest

from ticket_booking import calculate_fare, process_trip


class TicketBookingTests(unittest.TestCase):
    def test_normal_source_to_destination(self):
        self.assertEqual(calculate_fare("A", "C"), 25)

    def test_wrap_around_from_later_stop_to_earlier_stop(self):
        self.assertEqual(calculate_fare("D", "B"), 65)

    def test_adjacent_stops(self):
        self.assertEqual(calculate_fare("B", "C"), 15)

    def test_case_insensitive_input(self):
        self.assertEqual(calculate_fare("a", "C"), 25)

    def test_input_spaces_and_case(self):
        self.assertEqual(calculate_fare("  a ", " c "), 25)

    def test_invalid_source(self):
        self.assertEqual(process_trip("X", "B"), "INVALID INPUT")

    def test_invalid_destination(self):
        self.assertEqual(process_trip("A", "X"), "INVALID INPUT")

    def test_same_source_and_destination(self):
        self.assertEqual(process_trip(" e ", "E"), "INVALID OUTPUT")


if __name__ == "__main__":
    unittest.main()
