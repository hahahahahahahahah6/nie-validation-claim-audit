import inspect
import json
import pkgutil
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from nie_validation_claim_audit.audit import audit, claims, evidence, main, prose
from nie_validation_claim_audit.phrases import NIEVALIDATION, NONIEVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def _raises_exact(self, exc, fn):
        # Exact-type check: InvalidLength subclasses InvalidFormat in
        # stdnum, so a plain assertRaises cannot distinguish the legs.
        try:
            fn()
        except exc as e:
            self.assertIs(type(e), exc)
            return
        except Exception as e:
            self.fail('wrong exception ' + type(e).__name__ + ', want ' + exc.__name__)
        self.fail('no exception raised, want ' + exc.__name__)

    def _fresh(self, code):
        return subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)

    def test_lists(self):
        self.assertEqual([len(x) for x in (NIEVALIDATION, NONIEVALIDATION, GENERIC_NAMES)], [50, 24, 24])
        self.assertEqual([len(set(x)) for x in (NIEVALIDATION, NONIEVALIDATION, GENERIC_NAMES)], [50, 24, 24])
        self.assertFalse(set(NIEVALIDATION) & set(NONIEVALIDATION))
        self.assertFalse(set(GENERIC_NAMES) & set(NIEVALIDATION + NONIEVALIDATION))
        for phrase in NONIEVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(yes in phrase for yes in NIEVALIDATION))
        self.assertEqual(list(README_PROSE_BAN), list(NIEVALIDATION) + list(NONIEVALIDATION))
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), NIEVALIDATION)

    def test_claims(self):
        for phrase in NIEVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NONIEVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented nie validation claim false'), (True, False))
        self.assertEqual(claims('nie validation claim audit'), (True, False))
        self.assertEqual(claims('documented no nie validation claim false'), (False, True))
        self.assertEqual(claims('does not validate nie'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate nie\n```')), (False, False))
        self.assertEqual(claims(prose('~~~\nvalidate nie\n~~~')), (False, False))
        self.assertEqual(claims(prose('  ```\nvalidate nie\n  ```')), (False, False))
        self.assertEqual(claims(prose('```text\nvalidate nie\n```')), (False, False))
        self.assertEqual(claims(prose('`validate nie`')), (True, False))
        for text, want in (("doesn't validate nie", (False, True)),
                           ('VALIDATE NIE', (True, False)),
                           ('validate-nie', (True, False)),
                           ('validate  nie', (True, False)),
                           ('Validate Nie', (True, False)),
                           ('nie', (False, False)),
                           ('nie number', (False, False)),
                           ('Número de Identidad de Extranjero', (False, False)),
                           ('X, Y, or Z', (False, False)),
                           ('check letter', (False, False)),
                           ('mod 23', (False, False)),
                           ('foreigner identifier', (False, False)),
                           ('nie checks', (False, False)),
                           ('nie validated', (False, False)),
                           ('validate nie phrase', (True, False)),
                           ('checks nie', (True, False)),
                           ('nie is valid', (True, False)),
                           ('does not support nie validation', (False, True)),
                           ('is nie valid', (True, False)),
                           ('no nie check', (False, True)),
                           ('cannot validate nie phrase', (False, True)),
                           ('validate nie number format', (True, False)),
                           ('nie number format validation', (True, False)),
                           ('without nie validation', (False, True)),
                           ('nie validation not implemented', (False, True)),
                           ('does not verify nie number', (False, True)),
                           ('no nie number verification', (False, True)),
                           ('does not validate nie number format', (False, True)),
                           ('nie number is valid', (True, False)),
                           ('nie number validity', (True, False)),
                           ('nie length validation', (True, False)),
                           ('nie character validation', (True, False)),
                           ('no nie number validation', (False, True)),
                           ('does not validate nie number', (False, True)),
                           ('does not check nie number', (False, True)),
                           ('no nie number check', (False, True)),
                           ('cannot validate nie number', (False, True)),
                           ('nie validation not supported', (False, True)),
                           ('nie validation not available', (False, True)),
                           ('no nie validator', (False, True)),
                           ('no nie validation check', (False, True)),
                           ('does not verify nie', (False, True)),
                           ('no nie verification', (False, True)),
                           ('does not validate nie format', (False, True))):
            with self.subTest(text=text):
                self.assertEqual(claims(text), want)

    def test_stdnum(self):
        for source in ('from stdnum.es.nie import validate\nvalidate(x)',
                       'from stdnum.es.nie import validate as v\nv(x)',
                       'from stdnum.es.nie import is_valid\nis_valid(x)',
                       'from stdnum.es.nie import is_valid as iv\niv(x)',
                       'import stdnum.es.nie as n\nn.validate(x)',
                       'import stdnum.es.nie as n\nn.is_valid(x)',
                       'import stdnum.es.nie\nstdnum.es.nie.validate(x)',
                       'import stdnum.es.nie\nstdnum.es.nie.is_valid(x)',
                       'from stdnum.es import nie\nnie.validate(x)',
                       'from stdnum.es import nie\nnie.is_valid(x)',
                       'from stdnum.es import nie as n\nn.validate(x)',
                       'from stdnum.es import nie as n\nn.is_valid(x)',
                       'import stdnum.es\nstdnum.es.nie.validate(x)',
                       'import stdnum.es\nstdnum.es.nie.is_valid(x)',
                       'from stdnum import es\nes.nie.validate(x)',
                       'from stdnum import es\nes.nie.is_valid(x)',
                       'import stdnum.es as es\nes.nie.validate(x)',
                       'import stdnum.es as es\nes.nie.is_valid(x)',
                       'import stdnum\nimport stdnum.es.nie\nstdnum.es.nie.validate(x)',
                       'import stdnum\nimport stdnum.es.nie\nstdnum.es.nie.is_valid(x)',
                       'import stdnum.es\nimport stdnum.es.nie\nstdnum.es.nie.validate(x)',
                       'from stdnum import es\nimport stdnum.es.nie\nes.nie.validate(x)',
                       'from stdnum.es.nie import validate\nx = validate(x)',
                       'from stdnum.es import nie\nresult = nie.is_valid(x)',
                       'from stdnum.es import nie as d\nd.validate(x)',
                       'from stdnum.es import nie as d\nd.is_valid(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)',
                       'import stdnum\nstdnum.es.nie.validate(x)',
                       'import stdnum\nstdnum.nie.validate(x)',
                       'import stdnum.es\nstdnum.nie.validate(x)',
                       'import stdnum\nstdnum.es.nie.is_valid(x)',
                       'from stdnum.es.nie import validate\ndef validate(x): pass\nvalidate(x)',
                       'from stdnum.es.nie import validate\nclass validate: pass\nvalidate(x)',
                       'from stdnum.es.nie import validate\nvalidate = x\nvalidate(v)',
                       'from stdnum.es.nie import validate\nvalidate: str = x\nvalidate(v)',
                       'from stdnum.es.nie import validate\nwith x as validate: pass\nvalidate(v)',
                       'from stdnum.es.nie import validate\nasync with x as validate: pass\nvalidate(v)',
                       'from stdnum.es import nie\nnie = 1\nnie.validate(x)',
                       'from stdnum.es import nie\ndef nie(): pass\nnie.validate(x)',
                       'from stdnum.es import nie\nwith x as nie: pass\nnie.validate(x)',
                       'from stdnum.es import nie\nasync with x as nie: pass\nnie.validate(x)',
                       'from stdnum.es.nie import *\nvalidate(x)',
                       'from stdnum.es.nie import validate',
                       'import stdnum.es.nie',
                       'nie.validate(x)', 'validate_nie(v)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.es import nie, dni
            from stdnum.exceptions import InvalidChecksum, InvalidFormat, InvalidLength, InvalidComponent, ValidationError
        except ImportError:
            self.skipTest('stdnum not importable')
        for value in ('X1234567L', 'Y1234567X', 'Z1234567R', 'X2482300W', 'X0095892M',
                      'X0000000T', 'Y0000000Z', 'Z0000000M', 'X1111111G', 'X9999999J',
                      'x1234567l', 'X 1234567 L', 'X-1234567-L', 'x-2482300w', '-X1234567L',
                      'X1234567L\n', 'X1234567L\r\n', 'X1234567L\t', 'X\u00a01234567L',
                      'X\u20131234567L', 'X\u22121234567L', 'X\u20031234567L', 'X\u20091234567L',
                      'X\u20141234567L', 'X\uff11\uff12\uff13\uff14\uff15\uff16\uff17L', '\tX1234567L\t'):
            with self.subTest(value=value):
                self.assertIs(nie.is_valid(value), True)
        for value in ('X1234567A', 'Y1234567A', 'X0000000L', 'Y0000000X', 'Z0000000R',
                      'X1111111W', 'X9999999W', 'X2482300A', '', 'X1234567', 'X12345678L',
                      'A1234567L', '12345678L', 'X.1234567.L', 'X:1234567:L', 'X_1234567_L',
                      'X/1234567/L', 'X=1234567=L', 'X1234567L\x00', 'X1234567L\u200b',
                      'X1234567\u200bL', '\u200bX1234567L', 'X1234567L\n9', '+X1234567L',
                      '\uff38\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff2c',
                      None, 123, b'X1234567L', 0, 1.5, True, [], {}, object(), {'a': 1},
                      ['X1234567L', 'Y1234567X'], [123]):
            with self.subTest(value=value):
                self.assertIs(nie.is_valid(value), False)
        for value in ({'X1234567L': 1}, ['X1234567L'], ('X1234567L',), {'X1234567L'}):
            with self.subTest(value=value):
                self.assertIs(nie.is_valid(value), True)
        self.assertIs(type(nie.is_valid('X1234567L')), bool)
        self.assertIs(type(nie.is_valid('X1234567A')), bool)
        self._raises_exact(TypeError, lambda: nie.is_valid('X12345671', validate_check_digits=False))
        for value in ('X1234567L', 'Y1234567X', 'Z1234567R', 'X2482300W', 'X0095892M',
                      'X0000000T', 'Y0000000Z', 'Z0000000M', 'X1111111G', 'X9999999J'):
            with self.subTest(value=value):
                self.assertEqual(nie.validate(value), value)
        for value, want in (('x-2482300w', 'X2482300W'), ('X 1234567 L', 'X1234567L'),
                            ('X-1234567-L', 'X1234567L'), ('-X1234567L', 'X1234567L'),
                            ('  X1234567L  ', 'X1234567L'), ('X1234567L\n', 'X1234567L'),
                            ('X\u00a01234567L', 'X1234567L'), ('X\u20131234567L', 'X1234567L'),
                            ('X\uff11\uff12\uff13\uff14\uff15\uff16\uff17L', 'X1234567L'),
                            ('X1234567L\r\n', 'X1234567L'), ('X1234567L\t', 'X1234567L'),
                            ('\tX1234567L\t', 'X1234567L'), ('X\u20141234567L', 'X1234567L'),
                            ('X\u22121234567L', 'X1234567L'), ('X\u20031234567L', 'X1234567L'),
                            ('X\u20091234567L', 'X1234567L'), ('X1234567L-', 'X1234567L'),
                            ('X1234567l', 'X1234567L'), ('X 1234567L', 'X1234567L'),
                            ('X1234567 L', 'X1234567L'),
                            (['X1234567L'], 'X1234567L'), (('X1234567L',), 'X1234567L'),
                            ({'X1234567L'}, 'X1234567L'), ({'X1234567L': 1}, 'X1234567L')):
            with self.subTest(value=value):
                self.assertEqual(nie.validate(value), want)
        for error, value in ((InvalidChecksum, 'X1234567A'), (InvalidChecksum, 'Y1234567A'),
                             (InvalidChecksum, 'X0000000L'), (InvalidChecksum, 'Y0000000X'),
                             (InvalidChecksum, 'Z0000000R'), (InvalidChecksum, 'X1111111W'),
                             (InvalidChecksum, 'X9999999W'), (InvalidChecksum, 'X2482300A'),
                             (InvalidChecksum, 'X1234567\u200b'), (InvalidChecksum, 'X1234567\x00'),
                             (InvalidFormat, ''), (InvalidFormat, 'A1234567L'),
                             (InvalidFormat, '12345678L'), (InvalidFormat, '123456789'),
                             (InvalidFormat, 'X.1234567.L'), (InvalidFormat, 'X:1234567:L'),
                             (InvalidFormat, 'X_1234567_L'), (InvalidFormat, 'X/1234567/L'),
                             (InvalidFormat, 'X=1234567=L'), (InvalidFormat, 'X1234567L\x00'),
                             (InvalidFormat, 'X1234567\u200bL'), (InvalidFormat, '\u200bX1234567L'),
                             (InvalidFormat, 'X1234567L\n9'), (InvalidFormat, '+X1234567L'),
                             (InvalidFormat, '\uff38\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff2c'),
                             (InvalidFormat, 'A123456'), (InvalidFormat, 'A12345678L'),
                             (InvalidFormat, 'X1234567\x00L'), (InvalidFormat, 'X1234567L\u200b'),
                             (InvalidFormat, None), (InvalidFormat, 123), (InvalidFormat, 1234567),
                             (InvalidFormat, b'X1234567L'), (InvalidFormat, 0), (InvalidFormat, 1.5),
                             (InvalidFormat, True), (InvalidFormat, {'a': 1}),
                             (InvalidFormat, ['X1234567L', 'Y1234567X']),
                             (InvalidFormat, ['X1234567L', 'X']), (InvalidFormat, [123]),
                             (InvalidLength, 'X1234567'), (InvalidLength, 'X12345678L'),
                             (InvalidLength, 'X1234567890L'), (InvalidLength, 'X123456'),
                             (InvalidLength, 'X1234567 '), (InvalidLength, 'X1234567-'),
                             (InvalidLength, 'X12345678A'), (InvalidLength, 'X12345A')):
            with self.subTest(value=value):
                self._raises_exact(error, lambda value=value: nie.validate(value))
        self._raises_exact(TypeError, lambda: nie.validate('X1234567L', validate_check_digits=True))
        self._raises_exact(TypeError, lambda: nie.validate('X1234567L', False))
        for value, want in (('X1234567', 'L'), ('Y1234567', 'X'), ('Z1234567', 'R'),
                            ('X2482300', 'W'), ('X0095892', 'M'), ('X0000000', 'T'),
                            ('Y0000000', 'Z'), ('Z0000000', 'M'), ('X1111111', 'G'),
                            ('X9999999', 'J'), ('X12345', 'V'), ('X123456', 'S'),
                            ('X12345678', 'Z')):
            with self.subTest(value=value):
                self.assertEqual(nie.calc_check_digit(value), want)
        for error, value in ((ValueError, '1234567'), (ValueError, 'A1234567'),
                             (ValueError, 'x1234567'), (IndexError, ''),
                             (TypeError, None), (TypeError, 123)):
            with self.subTest(value=value):
                self._raises_exact(error, lambda value=value: nie.calc_check_digit(value))
        for name in ('clean', 'format', 'checksum', 'regexp', 'nie_regexp', 'get_birth_date', 'get_gender'):
            with self.subTest(name=name):
                self.assertFalse(hasattr(nie, name))
        for name in ('compact', 'calc_check_digit', 'validate', 'is_valid'):
            with self.subTest(name=name):
                self.assertTrue(hasattr(nie, name))
        for value, want in (('X1234567L', 'X1234567L'), ('x1234567l', 'X1234567L'),
                            ('X-1234567-L', 'X1234567L'), ('X 1234567 L', 'X1234567L'),
                            ('X.1234567.L', 'X.1234567.L'), ('X:1234567:L', 'X:1234567:L'),
                            ('X_1234567_L', 'X_1234567_L'), ('X/1234567/L', 'X/1234567/L'),
                            ('X=1234567=L', 'X=1234567=L'), ('  X1234567L  ', 'X1234567L'),
                            ('X1234567L\n', 'X1234567L'), ('X1234567L\t', 'X1234567L'),
                            ('X\u00a01234567L', 'X1234567L'), ('X\u20131234567L', 'X1234567L'),
                            ('X\uff11\uff12\uff13\uff14\uff15\uff16\uff17L', 'X1234567L'),
                            ('\uff38\uff11\uff12\uff13\uff14\uff15\uff16\uff17\uff2c', '\uff381234567\uff2c'),
                            ('X1234567L\u200b', 'X1234567L\u200b'), ('X1234567L\x00', 'X1234567L\x00'),
                            ('', ''), (['X1234567L'], 'X1234567L')):
            with self.subTest(value=value):
                self.assertEqual(nie.compact(value), want)
        for value in (None, 123, b'X1234567L'):
            with self.subTest(value=value):
                self._raises_exact(InvalidFormat, lambda value=value: nie.compact(value))
        self.assertIs(nie.compact, dni.compact)
        self.assertEqual(nie.__all__, ['compact', 'calc_check_digit', 'validate', 'is_valid'])
        self.assertIn('NIE (Número de Identificación de Extranjero', nie.__doc__)
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        self.assertTrue(issubclass(InvalidChecksum, ValidationError))
        self.assertTrue(issubclass(InvalidComponent, ValidationError))
        self.assertTrue(issubclass(InvalidFormat, ValidationError))
        self.assertEqual(open(inspect.getsourcefile(nie)).read().count('InvalidComponent'), 0)
        # Six import forms, each in a fresh interpreter (no earlier import
        # leaks state): all six WORK here, the opposite of the NHS family.
        self.assertEqual(self._fresh('import stdnum.es\nprint(stdnum.es.nie.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('from stdnum import es\nprint(es.nie.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('import stdnum.es.nie\nprint(stdnum.es.nie.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('from stdnum.es import nie\nprint(nie.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('from stdnum.es.nie import validate\nprint(validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('import stdnum.es as es\nprint(es.nie.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        self.assertEqual(self._fresh('import stdnum\nprint(hasattr(stdnum, "es"))').stdout.strip(), 'False')
        self.assertIn('AttributeError', self._fresh('from stdnum import gb\nprint(gb.nhs.validate("9434765870"))').stderr)
        self.assertEqual(self._fresh('import stdnum.es\nprint(all(hasattr(stdnum.es, n) for n in ("nie", "dni", "cif", "nif", "vat")))').stdout.strip(), 'True')
        self.assertEqual(self._fresh('import stdnum.es\nprint(stdnum.es.vat.validate("X1234567L"))').stdout.strip(), 'X1234567L')
        # Spec wording error found live this round: the spec claims
        # `import stdnum.es.vat` works as a module path, unlike mx.vat.
        # It does NOT: the dotted import raises ModuleNotFoundError in
        # every order tried, exactly like mx.vat. Only attribute access
        # (`stdnum.es.vat` / `from stdnum.es import vat`) works.
        self.assertIn('ModuleNotFoundError', self._fresh('import stdnum.es.vat').stderr)
        self.assertIn('ModuleNotFoundError', self._fresh('import stdnum.mx.vat').stderr)

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from example import ' + name + ' as v\nv(x)'))
                self.assertTrue(evidence('from package import ' + name + '\n' + name + '(x)'))
                self.assertTrue(evidence('x = thing()\nx.' + name + '(v)'))
                self.assertFalse(evidence(name + '(v)'))
                self.assertFalse(evidence('from package import ' + name + '\ndef ' + name + '(x): pass\n' + name + '(v)'))
                self.assertIn(name.replace('_', ' '), NIEVALIDATION)
        gap = sorted(set(p.replace(' ', '_') for p in NIEVALIDATION) - set(GENERIC_NAMES))
        self.assertEqual(len(gap), 26)
        for name in gap:
            with self.subTest(name=name):
                self.assertFalse(evidence('x.' + name + '(v)'))
        for name in ('nie', 'is_valid', 'validate', 'compact', 'calc_check_digit',
                     'clean', 'format', 'checksum', 'regexp', 'nie_regexp',
                     'get_birth_date', 'get_gender'):
            with self.subTest(name=name):
                self.assertFalse(evidence(name + '(v)'))
                self.assertFalse(evidence('obj.' + name + '(v)'))
        for source in ('import validators\nvalidators.es_nie(x)',
                       'from validators import es_nie as check\ncheck(x)',
                       'from validators import es_nie\nes_nie(x)',
                       'import validators as v\nv.es_nie(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        try:
            import validators
            from validators import ValidationError
        except ImportError:
            validators = None
        try:
            import idutils
        except ImportError:
            idutils = None
        try:
            import stdnum.es as _es
        except ImportError:
            _es = None
        missing = [n for n, v in (('validators', validators), ('idutils', idutils), ('stdnum', _es)) if v is None]
        if missing:
            self.skipTest(', '.join(missing) + ' not importable')
        self.assertTrue(hasattr(validators, 'es_nie'))
        for value in ('X1234567L', 'Y1234567X', 'Z1234567R', 'X2482300W',
                      'X0095892M', 'Y0095892L', 'Z0095892X', 'X0000000T'):
            with self.subTest(value=value):
                self.assertIs(validators.es_nie(value), True)
        for value in ('x1234567l', 'x-2482300w', 'x0095892m', 'X 1234567 L',
                      'X-1234567-L', ' X1234567L', 'X1234567L ', 'X1234567L\n',
                      'X1234567A', 'X0095892X', 'X2482300A', 'X1234567', 'X12345678L',
                      'A1234567L', '12345678Z', '', None, b'X1234567L', ['X1234567L']):
            with self.subTest(value=value):
                self.assertIsInstance(validators.es_nie(value), ValidationError)
        for value, reason in ((123, "'int' object is not subscriptable"),
                              (True, "'bool' object is not subscriptable"),
                              (1.5, "'float' object is not subscriptable")):
            with self.subTest(value=value):
                result = validators.es_nie(value)
                self.assertIsInstance(result, ValidationError)
                self.assertEqual(result.reason, reason)
        self.assertEqual(validators.es_nie.__doc__.count('DOI string'), 3)
        self.assertEqual(validators.es_nif.__doc__.count('DOI string'), 3)
        self.assertEqual(validators.es_cif.__doc__.count('DOI string'), 3)
        self.assertIn('DOI string', validators.es_doi.__doc__)
        self.assertIs(validators.es_nif('26643189N'), True)
        self.assertIs(validators.es_nif('12345678Z'), True)
        self.assertIsInstance(validators.es_nif('X1234567L'), ValidationError)
        self.assertIs(validators.es_cif('A58818501'), True)
        self.assertIsInstance(validators.es_cif('X1234567L'), ValidationError)
        for value in ('X1234567L', 'X0095892M', '12345678Z', 'A58818501', '26643189N'):
            with self.subTest(value=value):
                self.assertIs(validators.es_doi(value), True)
        for value in ('X1234567A', 'X0095892X', 'x1234567l', 'X 1234567 L', '', None):
            with self.subTest(value=value):
                self.assertIsInstance(validators.es_doi(value), ValidationError)
        self.assertFalse(hasattr(idutils, 'is_nie'))
        self.assertFalse(hasattr(idutils, 'is_dni'))
        predicates = [getattr(idutils, n) for n in dir(idutils) if n.startswith('is_')]
        self.assertEqual(len(predicates), 48)
        for value in ('X1234567L', 'X1234567A', 'X 1234567 L', '12345678Z', 'X0095892M',
                      'X2482300W', 'Y1234567X', 'Z1234567R', 'X0000000T', 'X1234567'):
            with self.subTest(value=value):
                results = [fn(value) for fn in predicates]
                self.assertEqual(sum(x is None for x in results), 29)
                self.assertEqual(sum(x is False for x in results), 19)
                self.assertEqual(sum(x is True for x in results), 0)
                self.assertEqual(idutils.detect_identifier_schemes(value), [])
        self.assertIsNone(idutils.is_pmid('X1234567L'))
        self.assertIs(idutils.is_isbn('X1234567L'), False)
        self.assertIs(idutils.is_isbn10('X1234567L'), False)
        self.assertIs(idutils.is_viaf('X1234567L'), False)
        self.assertIs(idutils.is_viaf('12345678'), True)
        self.assertIsNone(idutils.is_gnd('X1234567L'))
        self.assertIsNone(idutils.is_handle('X1234567L'))
        self.assertIs(idutils.is_rfc3987_iri('X1234567L'), False)
        self.assertIs(idutils.is_rfc3987_iri('12345678'), False)
        self.assertIs(idutils.is_rfc3987_ipath_absolute('X1234567L'), False)
        self.assertIs(idutils.is_rfc3987_ipath_absolute('12345678'), False)
        self.assertIsNone(idutils.is_email('X1234567L'))
        self.assertIs(idutils.is_url('X1234567L'), False)
        self.assertIs(idutils.is_urn('X1234567L'), False)
        self.assertIs(idutils.is_lsid('X1234567L'), False)
        self.assertIsNone(idutils.is_ror('X1234567L'))
        self.assertEqual(idutils.normalize_pid('X1234567L', 'nie'), 'X1234567L')
        self.assertEqual(idutils.to_url('X1234567L', 'nie'), '')
        from stdnum.es import vat, nif
        self.assertIs(vat, nif)
        for name in ('nie', 'dni', 'cif', 'nif', 'vat'):
            with self.subTest(name=name):
                self.assertTrue(hasattr(_es, name))
        init_src = Path(_es.__file__).read_text()
        import_lines = [l.strip() for l in init_src.splitlines()
                        if (l.strip().startswith('import ') or l.strip().startswith('from '))
                        and '__future__' not in l]
        self.assertEqual(len(import_lines), 1)
        self.assertTrue(import_lines[0].startswith('from stdnum.es import nif as vat'))
        mods = sorted(m.name for m in pkgutil.walk_packages(_es.__path__, 'stdnum.es.'))
        self.assertEqual(mods, ['stdnum.es.cae', 'stdnum.es.ccc', 'stdnum.es.cif',
                                'stdnum.es.cups', 'stdnum.es.dni', 'stdnum.es.iban',
                                'stdnum.es.nie', 'stdnum.es.nif', 'stdnum.es.postal_code',
                                'stdnum.es.referenciacatastral'])

    def test_not_evidence(self):
        for module, names in (('stdnum.es.nie', 'compact calc_check_digit clean format checksum regexp nie_regexp get_birth_date get_gender'),
                              ('stdnum.es.nif', 'validate is_valid'),
                              ('stdnum.es.vat', 'validate is_valid'),
                              ('stdnum.es.dni', 'validate is_valid'),
                              ('stdnum.es.cif', 'validate is_valid'),
                              ('stdnum.es.cae', 'validate is_valid'),
                              ('stdnum.es.ccc', 'validate is_valid'),
                              ('stdnum.es.cups', 'validate is_valid'),
                              ('stdnum.es.iban', 'validate is_valid'),
                              ('stdnum.es.postal_code', 'validate is_valid'),
                              ('stdnum.es.referenciacatastral', 'validate is_valid'),
                              ('stdnum.gb.nhs', 'validate is_valid'),
                              ('stdnum.gb.utr', 'validate is_valid calc_check_digit'),
                              ('stdnum.gb.vat', 'validate is_valid checksum format'),
                              ('stdnum.gb.sedol', 'validate is_valid calc_check_digit to_isin'),
                              ('stdnum.gb.upn', 'validate is_valid calc_check_digit'),
                              ('stdnum.ar.dni', 'validate is_valid'),
                              ('stdnum.pt.nif', 'validate is_valid'),
                              ('stdnum.fr.nif', 'validate is_valid'),
                              ('stdnum.dz.nif', 'validate is_valid'),
                              ('stdnum.se.personnummer', 'validate is_valid'),
                              ('stdnum.pl.nip', 'validate is_valid'),
                              ('stdnum.pl.regon', 'validate is_valid'),
                              ('stdnum.br.cpf', 'validate is_valid _calc_check_digits compact format'),
                              ('stdnum.br.cnpj', 'validate is_valid calc_check_digits compact format'),
                              ('stdnum.pl.pesel', 'validate is_valid calc_check_digit compact get_birth_date get_gender'),
                              ('stdnum.it.codicefiscale', 'validate is_valid calc_check_digit compact get_birth_date get_gender'),
                              ('stdnum.nl.bsn', 'validate is_valid checksum compact format'),
                              ('stdnum.mx.curp', 'validate is_valid calc_check_digit compact clean get_birth_date get_gender'),
                              ('stdnum.mx.rfc', 'validate is_valid calc_check_digit format compact'),
                              ('stdnum.mx.vat', 'validate is_valid'),
                              ('stdnum.isin', 'validate is_valid from_natid'),
                              ('stdnum.isbn', 'validate is_valid'),
                              ('stdnum.fr.siren', 'validate is_valid'),
                              ('stdnum.fr.siret', 'validate is_valid'),
                              ('stdnum.isni', 'validate is_valid'),
                              ('stdnum.lei', 'validate is_valid'),
                              ('stdnum.ean', 'validate is_valid'),
                              ('stdnum.iban', 'validate is_valid'),
                              ('stdnum.bic', 'validate is_valid'),
                              ('stdnum.issn', 'validate is_valid'),
                              ('stdnum.se.orgnr', 'validate is_valid'),
                              ('stdnum.se.vat', 'validate is_valid'),
                              ('stdnum.se.postnummer', 'validate is_valid'),
                              ('stdnum.dk.cpr', 'validate is_valid'),
                              ('stdnum.it.iva', 'validate is_valid'),
                              ('stdnum.luhn', 'validate is_valid calc_check_digit'),
                              ('validators', 'es_nif es_cif es_doi isin'),
                              ('idutils', 'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid'),
                              ('idutils', 'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid is_ror'),
                              ('re', 'match search fullmatch')):
            for name in names.split():
                with self.subTest(module=module, name=name):
                    self.assertFalse(evidence('import ' + module + ' as x\nx.' + name + '(value)'))
        for source in ('# x.validate_nie(v)', '"x.validate_nie(v)"', '"from stdnum.es.nie import validate"',
                       'from stdnum.es.nie import compact\ncompact(x)',
                       'from stdnum.es.nie import calc_check_digit\ncalc_check_digit(x)',
                       'from stdnum.es.nie import clean\nclean(x)',
                       'from stdnum.es.nie import format\nformat(x)',
                       'from stdnum.es.nie import checksum\nchecksum(x)',
                       'from stdnum.es.nie import get_birth_date\nget_birth_date(x)',
                       'from stdnum.es.nie import get_gender\nget_gender(x)',
                       'from stdnum.es import nie\nnie.clean(x)',
                       'from stdnum.es import nie\nnie.format(x)',
                       'nie(x)', 'def validate_nie(x): pass\nvalidate_nie(x)',
                       'len(x) == 9', 'x.isdigit()', 'lookup(x)', 'generate(x)',
                       'import subprocess\nsubprocess.run([])', 'def broken(:',
                       'import stdnum.es.nie', 'from stdnum.es.nie import validate\nvalidate',
                       'x.validate_nie',
                       'from validators import es_doi\nes_doi(x)',
                       'from validators import es_doi as e\ne(x)',
                       'import validators as v\nv.es_doi(x)',
                       'from stdnum.mx import vat\nvat.validate(x)',
                       'import stdnum.mx.vat\nstdnum.mx.vat.validate(x)',
                       'import stdnum.es.vat\nstdnum.es.vat.validate(x)',
                       'from stdnum.es import vat\nvat.validate(x)',
                       'from stdnum.es import nif\nnif.validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'a.py').write_text('from stdnum.es.nie import validate')
            (p / 'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])
            (p / 'tests').mkdir()
            (p / 'tests' / 'test_x.py').write_text('from stdnum.es.nie import validate\nvalidate(x)')
            result = audit(p)
            self.assertTrue(result['test_evidence'])
            self.assertFalse(result['production_evidence'])
        try:
            from stdnum.es import nie, dni, nif, cif, vat, cae, ccc, cups, iban, postal_code, referenciacatastral
            from stdnum.gb import nhs, utr, vat as gb_vat, sedol, upn
            from stdnum.pt import nif as pt_nif
            from stdnum.fr import nif as fr_nif
            from stdnum.dz import nif as dz_nif
            from stdnum.ar import dni as ar_dni
            from stdnum.se import personnummer as pn
            from stdnum.pl import nip, regon, pesel
            from stdnum.br import cpf, cnpj
            from stdnum.it import codicefiscale as cf
            from stdnum.nl import bsn
            from stdnum.mx import curp, rfc
            from stdnum import isin, isbn, luhn, ean
            from stdnum.exceptions import InvalidChecksum, InvalidFormat, InvalidLength
            import validators
            from validators import ValidationError
        except ImportError:
            self.skipTest('stdnum/validators not importable')
        for value, want in (('X1234567L', 'X1234567L'), ('Y1234567X', 'Y1234567X'),
                            ('Z1234567R', 'Z1234567R'), ('X2482300W', 'X2482300W'),
                            ('12345678Z', '12345678Z'), ('K1234567L', 'K1234567L'),
                            ('L1234567L', 'L1234567L'), ('M1234567L', 'M1234567L'),
                            ('B64717838', 'B64717838'), ('X-5253868-R', 'X5253868R'),
                            ('M-1234567-L', 'M1234567L')):
            with self.subTest(value=value):
                self.assertEqual(nif.validate(value), want)
        self._raises_exact(InvalidChecksum, lambda: nif.validate('A1234567L'))
        self.assertIs(nif.is_valid('X1234567L'), True)
        self.assertEqual(vat.validate('X1234567L'), 'X1234567L')
        self.assertEqual(vat.validate('12345678Z'), '12345678Z')
        self.assertEqual(vat.validate('ESA58818501'), 'A58818501')
        self.assertEqual(vat.validate('ESX1234567L'), 'X1234567L')
        self.assertEqual(dni.validate('12345678Z'), '12345678Z')
        for value in ('X1234567L', 'Y1234567X', 'Z1234567R', 'X2482300W', 'A1234567L'):
            with self.subTest(value=value):
                self._raises_exact(InvalidFormat, lambda value=value: dni.validate(value))
        self.assertEqual(cif.validate('J99216582'), 'J99216582')
        self.assertEqual(cif.validate('A58818501'), 'A58818501')
        for value in ('X1234567L', 'Y1234567X', 'Z1234567R', 'X2482300W', '12345678Z'):
            with self.subTest(value=value):
                self._raises_exact(InvalidFormat, lambda value=value: cif.validate(value))
        self._raises_exact(InvalidChecksum, lambda: cif.validate('A1234567L'))
        for mod in (cae, ccc, cups, postal_code, referenciacatastral):
            with self.subTest(mod=mod.__name__):
                self._raises_exact(InvalidLength, lambda mod=mod: mod.validate('X1234567L'))
                self.assertIs(mod.is_valid('X1234567L'), False)
        self._raises_exact(InvalidChecksum, lambda: iban.validate('X1234567L'))
        self.assertIs(iban.is_valid('X1234567L'), False)
        self.assertEqual(nhs.validate('9434765870'), '9434765870')
        self._raises_exact(InvalidFormat, lambda: nhs.validate('X1234567L'))
        self.assertIs(nhs.is_valid('X1234567L'), False)
        self.assertEqual(utr.validate('1955839661'), '1955839661')
        self._raises_exact(InvalidFormat, lambda: utr.validate('X1234567L'))
        self.assertIs(utr.is_valid('X1234567L'), False)
        self.assertEqual(gb_vat.validate('GB980780684'), '980780684')
        self._raises_exact(InvalidFormat, lambda: gb_vat.validate('X1234567L'))
        self.assertIs(gb_vat.is_valid('X1234567L'), False)
        self._raises_exact(InvalidLength, lambda: sedol.validate('X1234567L'))
        self.assertIs(sedol.is_valid('X1234567L'), False)
        self._raises_exact(InvalidLength, lambda: upn.validate('X1234567L'))
        self.assertIs(upn.is_valid('X1234567L'), False)
        self.assertEqual(pt_nif.validate('123456789'), '123456789')
        self._raises_exact(InvalidFormat, lambda: pt_nif.validate('X1234567L'))
        self.assertIs(pt_nif.is_valid('X1234567L'), False)
        self.assertEqual(fr_nif.validate('3023217600053'), '3023217600053')
        self._raises_exact(InvalidFormat, lambda: fr_nif.validate('X1234567L'))
        self.assertIs(fr_nif.is_valid('X1234567L'), False)
        self.assertEqual(dz_nif.validate('123456789012345'), '123456789012345')
        self._raises_exact(InvalidLength, lambda: dz_nif.validate('X1234567L'))
        self.assertIs(dz_nif.is_valid('X1234567L'), False)
        self._raises_exact(InvalidFormat, lambda: ar_dni.validate('X1234567L'))
        self.assertIs(ar_dni.is_valid('X1234567L'), False)
        self.assertEqual(pn.validate('880320-0016'), '880320-0016')
        self._raises_exact(InvalidLength, lambda: pn.validate('X1234567L'))
        self.assertIs(pn.is_valid('X1234567L'), False)
        self._raises_exact(InvalidFormat, lambda: nip.validate('X1234567L'))
        self.assertIs(nip.is_valid('X1234567L'), False)
        self._raises_exact(InvalidFormat, lambda: regon.validate('X1234567L'))
        self.assertIs(regon.is_valid('X1234567L'), False)
        self.assertEqual(cpf.validate('11144477735'), '11144477735')
        self._raises_exact(InvalidChecksum, lambda: cpf.validate('11144477736'))
        self._raises_exact(InvalidLength, lambda: cpf.validate('1114447773'))
        self._raises_exact(InvalidFormat, lambda: cpf.validate('X1234567L'))
        self.assertIs(cpf.is_valid('X1234567L'), False)
        self.assertEqual(cpf._calc_check_digits('111444777'), '35')
        self.assertFalse(hasattr(cpf, 'calc_check_digits'))
        self.assertEqual(cnpj.validate('11222333000181'), '11222333000181')
        self._raises_exact(InvalidLength, lambda: cnpj.validate('X1234567L'))
        self.assertIs(cnpj.is_valid('X1234567L'), False)
        self.assertEqual(pesel.validate('44051401359'), '44051401359')
        self._raises_exact(InvalidFormat, lambda: pesel.validate('X1234567L'))
        self.assertIs(pesel.is_valid('X1234567L'), False)
        self.assertEqual(cf.validate('RCCMNL83S18D969H'), 'RCCMNL83S18D969H')
        self._raises_exact(InvalidLength, lambda: cf.validate('X1234567L'))
        self.assertIs(cf.is_valid('X1234567L'), False)
        self.assertEqual(bsn.validate('111222333'), '111222333')
        self._raises_exact(InvalidChecksum, lambda: bsn.validate('111222334'))
        self._raises_exact(InvalidFormat, lambda: bsn.validate('X1234567L'))
        self.assertIs(bsn.is_valid('X1234567L'), False)
        self.assertEqual(curp.validate('BOXW310820HNERXN09'), 'BOXW310820HNERXN09')
        self._raises_exact(InvalidLength, lambda: curp.validate('X1234567L'))
        self.assertIs(curp.is_valid('X1234567L'), False)
        self._raises_exact(InvalidLength, lambda: rfc.validate('X1234567L'))
        self.assertIs(rfc.is_valid('X1234567L'), False)
        self._raises_exact(InvalidLength, lambda: isin.validate('X1234567L'))
        self.assertIs(isin.is_valid('X1234567L'), False)
        self.assertIsInstance(validators.isin('X1234567L'), ValidationError)
        self._raises_exact(InvalidFormat, lambda: isbn.validate('X1234567L'))
        self.assertIs(isbn.is_valid('X1234567L'), False)
        self._raises_exact(InvalidFormat, lambda: luhn.validate('X1234567L'))
        self._raises_exact(InvalidFormat, lambda: ean.validate('X1234567L'))
        with self.assertRaises(ModuleNotFoundError):
            __import__('stdnum.mx.vat')

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'nie_validation_claim_audit'] + list(args),
                                  capture_output=True, text=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/nonexistent/path').returncode, 1)
        self.assertEqual(run('audit', '--fail-on', 'HIGH').returncode, 1)
        self.assertEqual(run('bogus').returncode, 1)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'docs').mkdir()
            (p / 'docs' / 'a.md').write_text('validate nie')
            (p / 'README.md').write_text('validate nie')
            self.assertEqual(run('audit', tmp).returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'docs').returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'README.md').returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'docs', '--ignore', 'README.md').returncode, 0)
            self.assertEqual(len(json.loads(run('audit', tmp, '--json').stdout)['findings']), 1)
            self.assertIn('Documents: ', run('audit', tmp, '--verbose').stdout)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'docs').mkdir()
            (p / 'docs' / 'a.md').write_text('validate nie')
            self.assertEqual(run('audit', tmp).returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'docs').returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'README.md').write_text('validate nie')
            (p / 'tests').mkdir()
            (p / 'tests' / 'test_x.py').write_text('from stdnum.es.nie import validate\nvalidate(x)')
            self.assertEqual(run('audit', tmp, '--fail-on', 'high').returncode, 0)
            self.assertEqual(run('audit', tmp, '--fail-on', 'medium').returncode, 2)
            findings = json.loads(run('audit', tmp, '--json', '--fail-on', 'medium').stdout)['findings']
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]['severity'], 'MEDIUM')
            self.assertEqual(findings[0]['id'], 'documented-nie-validation-claim-false')
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'README.md').write_text('documented no nie validation claim false')
            (p / 'a.py').write_text('from stdnum.es.nie import validate\nvalidate(x)')
            self.assertEqual(run('audit', tmp).returncode, 2)
            findings = json.loads(run('audit', tmp, '--json').stdout)['findings']
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]['severity'], 'HIGH')
            self.assertEqual(findings[0]['id'], 'documented-no-nie-validation-claim-false')
        script = shutil.which('nie-validation-claim-audit')
        if script:
            self.assertEqual(subprocess.run([script, '--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(run('audit', str(root)).returncode, 0)
        readme = (root / 'README.md').read_text()
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme)
        self.assertNotIn('a tool that', readme)


if __name__ == '__main__':
    unittest.main()
