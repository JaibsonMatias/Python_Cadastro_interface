import ast
import unittest
from pathlib import Path


class TestInterfaceCadastro(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = Path(__file__).parents[1] / "main.py"
        cls.tree = ast.parse(cls.source.read_text(encoding="utf-8"))

    def test_declara_aplicacao_e_inicializacao(self):
        classes = [node for node in self.tree.body if isinstance(node, ast.ClassDef)]
        self.assertTrue(any(node.name == "Aplicacao" for node in classes))
        calls = [node for node in ast.walk(self.tree) if isinstance(node, ast.Call)]
        self.assertTrue(any(isinstance(node.func, ast.Attribute) and node.func.attr == "mainloop" for node in calls))

    def test_contem_campos_principais_do_cadastro(self):
        source = self.source.read_text(encoding="utf-8")
        for label in ("Nome", "Telefone", "Cidade"):
            self.assertIn(label, source)


if __name__ == "__main__":
    unittest.main()
