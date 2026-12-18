"""Contrato V0.4 (sólo comprobación estática; CI compila con ESPHome)."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
class Loader(yaml.SafeLoader):
    pass
Loader.add_constructor("!secret", lambda loader, node: "!secret " + loader.construct_scalar(node))

class V04Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v03 = yaml.load((ROOT/'firmware/ir_multimarca_v03.yaml').read_text(),Loader=Loader)
        cls.v04 = yaml.load((ROOT/'firmware/ir_multimarca_v04.yaml').read_text(),Loader=Loader)
        cls.router = cls.v04['climate'][-1]['on_control'][0]['lambda']
        cls.rx = cls.v04['climate'][0]['on_state'][0]['lambda']

    def test_keeps_hardware_and_api(self):
        v=self.v04
        self.assertEqual(v['remote_transmitter']['pin'],'GPIO4')
        self.assertEqual(v['remote_receiver']['pin']['number'],'GPIO14')
        self.assertEqual(v['switch'][0]['pin'],'GPIO21')
        self.assertEqual(v['api']['encryption']['key'],'!secret api_encryption_key')
        self.assertIn('encryption',v['ota'][0])

    def test_preserves_profile_catalog_and_ids(self):
        old=self.v03['select'][0]; new=self.v04['select'][0]
        self.assertEqual(old['id'],new['id'])
        self.assertEqual(old['name'],new['name'])
        self.assertEqual(old['options'],new['options'])
        self.assertTrue(new['restore_value'])
        self.assertEqual(len(new['options']),14)

    def test_one_public_climate_and_same_engines(self):
        old=self.v03['climate']; v=self.v04['climate']
        self.assertEqual(len(v),len(old))
        self.assertEqual([c['id'] for c in v],[c['id'] for c in old])
        self.assertEqual(sum(not c.get('internal',False) for c in v),1)
        self.assertEqual(v[0]['receiver_id'],'ir_rx')
        for other in v[1:-1]:self.assertNotIn('receiver_id',other)

    def test_sync_opt_in_and_never_retransmits(self):
        sync=self.v04['switch'][1]
        self.assertEqual(sync['id'],'ir_midea_rx_sync')
        self.assertEqual(sync['restore_mode'],'ALWAYS_OFF')
        self.assertIn('if (!id(ir_midea_rx_sync).state) return;',self.rx)
        self.assertIn('if (millis() < 10000UL) return;',self.rx)
        self.assertIn('id(ir_profile).current_option() != "Midea"',self.rx)
        self.assertIn('id(ir_frontend).publish_state();',self.rx)
        self.assertNotIn('command.perform()',self.rx)
        self.assertNotIn('climate.control',self.rx)
        self.assertNotIn('remote_transmitter',self.rx)

    def test_midea_advanced_features_only(self):
        frontend=self.v04['climate'][-1]
        self.assertEqual(frontend['supported_modes'],['OFF','COOL','DRY','FAN_ONLY'])
        self.assertEqual(frontend['supported_fan_modes'],['AUTO','LOW','MEDIUM','HIGH'])
        self.assertEqual(frontend['supported_swing_modes'],['OFF','VERTICAL'])
        self.assertIn('if (!is_midea && (x.get_fan_mode()',self.router)
        self.assertIn('traits.supports_fan_mode',self.router)
        self.assertIn('command.set_fan_mode',self.router)
        self.assertIn('swing_command.set_swing_mode',self.router)
        self.assertNotIn('CLIMATE_MODE_HEAT',self.router)

    def test_no_ir_on_boot_or_profile_change(self):
        v=self.v04
        self.assertEqual(v['climate'][-1]['restore_mode'],'NO_RESTORE')
        self.assertEqual(v['climate'][-1]['initial_state']['mode'],'OFF')
        self.assertNotIn('remote_transmitter',str(v['select'][0]['on_value']))
        self.assertIn('mode == climate::CLIMATE_MODE_OFF && !x.get_mode().has_value()',self.router)
        self.assertIn('if (backend == nullptr)',self.router)

    def test_workflow_config_and_build(self):
        content=(ROOT/'.github/workflows/validate.yml').read_text()
        self.assertIn('esphome config firmware/ir_multimarca_v04.yaml',content)
        self.assertIn('esphome compile firmware/ir_multimarca_v04.yaml',content)
        for ver in ('ir_multimarca_lab.yaml','ir_mirage_magnum22_v02.yaml','ir_multimarca_v03.yaml'):
            self.assertIn('esphome compile firmware/'+ver,content)

    def test_no_real_secrets(self):
        self.assertIn('**/secrets.yaml',(ROOT/'.gitignore').read_text())

if __name__=='__main__': unittest.main()
