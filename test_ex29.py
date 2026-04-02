"""
Unit tests for ex29.py
Tests the basic functions: mostraLinha, mensagem, título, and soma
"""

import unittest
import sys
from io import StringIO
from ex29 import mostraLinha, mensagem, título, soma


class TestMostraLinha(unittest.TestCase):
    """Test cases for mostraLinha function"""
    
    def test_mostra_linha_prints_22_dashes(self):
        """Should print a line of 22 dashes"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        mostraLinha()
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        self.assertEqual(output.strip(), '----------------------')


class TestMensagem(unittest.TestCase):
    """Test cases for mensagem function"""
    
    def test_mensagem_prints_message_with_decorative_lines(self):
        """Should print the message surrounded by lines of 18 dashes"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        mensagem('SISTEMA DE ALUNOS')
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        lines = output.strip().split('\n')
        
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], '------------------')
        self.assertEqual(lines[1], 'SISTEMA DE ALUNOS')
        self.assertEqual(lines[2], '------------------')
    
    def test_mensagem_handles_empty_string(self):
        """Should handle empty string messages"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        mensagem('')
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        lines = output.strip().split('\n')
        
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], '------------------')
        self.assertEqual(lines[1], '')
        self.assertEqual(lines[2], '------------------')


class TestTitulo(unittest.TestCase):
    """Test cases for título function"""
    
    def test_titulo_prints_text_with_30_dashes(self):
        """Should print text surrounded by lines of 30 dashes"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        título('Curso em Vídeo')
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        lines = output.strip().split('\n')
        
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], '-' * 30)
        self.assertEqual(lines[1], 'Curso em Vídeo')
        self.assertEqual(lines[2], '-' * 30)
    
    def test_titulo_handles_text_with_spaces(self):
        """Should handle text with spaces correctly"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        título(' Curso em Vídeo ')
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        lines = output.strip().split('\n')
        
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[1], ' Curso em Vídeo ')


class TestSoma(unittest.TestCase):
    """Test cases for soma function"""
    
    def test_soma_prints_correct_sum_of_positive_integers(self):
        """Should print the correct sum of two positive integers"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        soma(4, 5)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        self.assertEqual(output.strip(), '9')
    
    def test_soma_handles_negative_numbers(self):
        """Should handle negative numbers correctly"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        soma(-3, 7)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        self.assertEqual(output.strip(), '4')
    
    def test_soma_handles_floating_point_numbers(self):
        """Should handle floating-point numbers correctly"""
        captured_output = StringIO()
        sys.stdout = captured_output
        
        soma(2.5, 3.5)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        self.assertEqual(output.strip(), '6.0')


if __name__ == '__main__':
    unittest.main()
