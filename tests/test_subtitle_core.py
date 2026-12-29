import unittest
import csv
import json
import io
from subtitle_core import timestamp, parse_srt, export, validate

class SubtitleTests(unittest.TestCase):
    def setUp(self):
        self.rows=[{"start":0.25,"end":2.5,"text":"Olá, mundo!"},{"start":3,"end":4.1,"text":"Hello\nworld."}]
    def test_timestamp_rollover(self):
        self.assertEqual(timestamp(3599.9996),"01:00:00,000")
    def test_srt_roundtrip(self):
        self.assertEqual(parse_srt(export(self.rows,"srt")),self.rows)
    def test_json(self):
        self.assertEqual(json.loads(export(self.rows,"json")),self.rows)
    def test_csv(self):
        self.assertEqual(list(csv.DictReader(io.StringIO(export(self.rows,"csv"))))[0]["text"],"Olá, mundo!")
    def test_invalid_timing(self):
        with self.assertRaises(ValueError):
            validate([{"start":2,"end":1,"text":"x"}])
    def test_invalid_srt(self):
        with self.assertRaises(ValueError):
            parse_srt("invalid")
    def test_bom_crlf(self):
        self.assertEqual(parse_srt("\ufeff1\r\n00:00:00,250 --> 00:00:02,500\r\nOlá, mundo!\r\n"), self.rows[:1])

if __name__=="__main__":
    unittest.main()
