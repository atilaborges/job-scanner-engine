import unittest
from core.detail_text_parser import extract_detail_fields


SAMPLE = """HORÁRIO DE TRABALHO De segunda a sexta-feira, das 9h às 18h.
MODELO DE CONTRATAÇÃO Pessoa Jurídica (PJ), formalização via MEI.
POR QUE FAZER PARTE? texto institucional.
Local de trabalho: São José - SC
Modalidade: Presencial
Publicado: 04/11/2026
Expira: 10/01/2027"""


class DetailTextParserTests(unittest.TestCase):
    def test_extracts_common_fields(self):
        fields = extract_detail_fields(SAMPLE)
        self.assertIn("9h às 18h", fields["work_schedule"])
        self.assertIn("Pessoa Jurídica", fields["contract_type"])
        self.assertEqual(fields["workplace"], "São José - SC")
        self.assertEqual(fields["work_mode"], "Presencial")
        self.assertEqual(fields["published"], "04/11/2026")
        self.assertEqual(fields["expires"], "10/01/2027")

    def test_missing_fields_are_none(self):
        fields = extract_detail_fields("Texto sem campos estruturados")
        self.assertTrue(all(value is None for value in fields.values()))

    def test_rejects_non_string(self):
        with self.assertRaises(TypeError):
            extract_detail_fields(None)


if __name__ == "__main__":
    unittest.main()
