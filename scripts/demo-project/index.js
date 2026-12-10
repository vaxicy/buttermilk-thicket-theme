// Buttermilk & Thicket Theme — three colour cards
import { readFile } from 'node:fs/promises';

const PALETTE = {
  buttermilk: '#B77076',
  thicket: '#9FB473',
  berryPlate: '#343C55',
  cream: '#FDF5E6',
  ink: '#0B3823',
};

export class Thicket {
  constructor(name = 'North thicket') {
    this.name = name;
    this.palette = PALETTE;
    this.tones = Object.keys(PALETTE).filter((k) => k !== 'ink');
  }

  blend(from, to, ratio = 0.5) {
    const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
    const [a, b] = [parse(from), parse(to)];
    return '#' + a.map((v, i) => Math.round(v * (1 - ratio) + b[i] * ratio)
      .toString(16).padStart(2, '0')).join('');
  }

  async readCard(file) {
    const content = await readFile(file, 'utf8');
    return { name: this.name, tones: this.tones.length,
             lines: content.split('\n').filter(Boolean).length, content };
  }
}

const thicket = new Thicket();
console.log(`thicket wash: ${thicket.blend(PALETTE.buttermilk, PALETTE.thicket)}`);
