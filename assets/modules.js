// Module compatibility and feature predicates. All capability data comes from modules.json.
const PROVIDE_TO_FEATURE = {
  display: 'display', touch: 'touch', camera: 'camera', mic: 'mic', speaker: 'speaker',
  sd_card: 'sd', imu: 'imu', rtc: 'rtc', environment_sensor: 'env', light_sensor: 'light',
  gps: 'gps', nfc: 'nfc', ir: 'ir', haptic: 'haptic', lora: 'lora', ethernet: 'ethernet',
  can: 'can', rs485: 'rs485', psram: 'psram',
};

export function featureOnboard(b, key) {
  const d = b.display;
  switch (key) {
    case 'display':
      if (!d || d.type == null) return null;
      return d.type !== 'none';
    case 'touch':
      if (!d || d.touch == null) return null;
      return !!d.touch;
    case 'camera': return b.camera;
    case 'buttons2': return b.buttons == null ? null : b.buttons >= 2;
    case 'wifi': return b.wifi == null ? null : b.wifi.length > 0;
    case 'ble': return b.ble != null;
    case 'thread':
      if (b.thread == null && b.zigbee == null) return null;
      return !!b.thread || !!b.zigbee;
    case 'lora': return b.lora;
    case 'ethernet': return b.ethernet;
    case 'imu': return b.imu == null ? null : (b.imu === '6-axis' || b.imu === '9-axis');
    case 'rtc': return b.rtc;
    case 'env': return b.environment_sensor;
    case 'light': return b.light_sensor;
    case 'mic': return b.mic;
    case 'speaker': return b.speaker;
    case 'sd': return b.sd_card;
    case 'psram': return b.psram_mb == null ? null : b.psram_mb >= 2;
    case 'can': return b.can;
    case 'rs485': return b.rs485;
    case 'usb_native': return b.usb_native;
    case 'grove': {
      if (!b.ecosystem) return null;
      return b.ecosystem.some((x) => x === 'grove' || x === 'qwiic' || x === 'stemma');
    }
    case 'headers': return b.ecosystem ? b.ecosystem.includes('headers-soldered') : null;
    case 'battery':
      if (b.battery_connector == null) return null;
      return b.battery_connector !== 'none';
    case 'charger': return b.battery_charger;
    case 'usbc': return b.usb_types == null ? null : b.usb_types.includes('usb-c');
    case 'widevin': {
      if (!b.vin_range) return null;
      const nums = (b.vin_range.match(/\d+/g) || []).map(Number);
      return nums.length > 0 && Math.max(...nums) >= 9;
    }
    default: return null;
  }
}

export function provideOnboard(b, provide) {
  if (['gps', 'nfc', 'ir', 'haptic'].includes(provide)) return b[provide];
  return featureOnboard(b, PROVIDE_TO_FEATURE[provide] || provide);
}

export function compatible(b, m) {
  if (!(b.ecosystem || []).includes(m.connector)) return false;
  if (m.compatible_brands != null && !m.compatible_brands.includes(b.brand_id)) return false;
  if (m.compatible_boards != null && !m.compatible_boards.includes(b.id)) return false;
  return true;
}

export function modulesFor(b, modules) {
  return modules.filter((m) => compatible(b, m));
}

export function moduleForFeature(b, key, modules) {
  return modules.find((m) => compatible(b, m) && m.provides.some((p) => (PROVIDE_TO_FEATURE[p] || p) === key)) || null;
}

export function featureState(b, key, modules, modsEnabled) {
  const on = featureOnboard(b, key);
  if (on === true) return 1;
  const m = moduleForFeature(b, key, modules);
  if (m) return modsEnabled ? 2 : 0;
  if (on === null) return -1;
  return 0;
}

export function stateWithModules(b, key, modules) {
  const on = featureOnboard(b, key);
  if (on === true) return 1;
  if (moduleForFeature(b, key, modules)) return 2;
  if (on === null) return -1;
  return 0;
}

export { PROVIDE_TO_FEATURE };
