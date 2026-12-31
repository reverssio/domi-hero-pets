import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from build import metadata, ROOT


class LicenseTest(TestCase):
    def test_license_is_bound_to_pet(self):
        listing = json.loads((ROOT / "pets/domi-wick/store.json").read_bytes())
        listing.pop("source", None)
        for name, license_id, other in [
            ("domi-camen", "CC-BY-NC-4.0", "CC-BY-4.0"),
            ("domi-wick", "CC-BY-4.0", "CC-BY-NC-4.0"),
        ]:
            pet = ROOT / "pets" / name
            def read(value):
                with patch.object(Path, "read_bytes", return_value=json.dumps(dict(listing, id=name, license=value)).encode()):
                    return metadata(pet)
            self.assertEqual(read(license_id)["license"], license_id)
            with self.assertRaises(ValueError):
                read(other)
