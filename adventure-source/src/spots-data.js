// ---------- What each place holds, besides its story: hidden spots, nests, things to gather, spots for two, campfires and landing places ----------
// Plain numbers, in steps, like everything else on a map. An id (d0, i1, …) never changes once released, because saves remember it. Add new ones at the end of a list. README.md says what each part means
const PLACES = {
  wickhollow: {
    door: [
      { id: 'd0', how: 'burn', x: 3.5, y: 9, r: 1.6, at: [5.09, 10.59], gift: 'b2x3 cake2' },
      { id: 'd1', how: 'push', x: 3, y: 28.5, r: 1.6, at: [5.08, 29.89], gift: 'p:honey' }
    ],
    land: [21, 30.5],
    camp: [20, 5],
    two: [
      { id: 't0', how: 'plates', x: 3.5, y: 35, r: 1.6, at: [5.37, 36.25], gift: 'egg:cindle:2', plates: [[7.87, 36.25], [9.870000000000001, 36.25]] }
    ],
    nest: { at: [33.13, 35.63], sp: ['cluckle', 'mosskit', 'cairnip', 'bumblit'] },
    pick: [['b0', 21.63, 3.63], ['b0', 38.13, 3.88], ['b2', 18.13, 15.38], ['o0', 11.63, 3.63], ['b0', 25.38, 15.38]],
  },
  thistledown: {
    door: [
      { id: 'd0', how: 'push', x: 34, y: 22, r: 2.6, at: [33.32, 25.43], gift: 'p:moss' },
      { id: 'd1', how: 'burn', x: 3.5, y: 4, r: 2.2, at: [5.36, 6.79], gift: 'seed1 b0x3' }
    ],
    ledge: [
      { id: 'l0', how: 'lift', x: 29.4, y: 19.6, at: [28.01, 17.71], to: [29.63, 18.38], gift: 'o1x3 cake1' }
    ],
    land: [19, 22],
    camp: [15, 34],
    two: [
      { id: 't0', how: 'hold', x: 3, y: 39.5, r: 1.6, at: [4.25, 41.37], gift: 'egg:flickhare:3', plates: [[6.25, 42.87]] }
    ],
    nest: { at: [32.88, 55.13] },
    pick: [['b0', 25.13, 3.38], ['b0', 8.38, 20.38], ['b1', 26.88, 39.63], ['o0', 22.38, 49.63], ['b2', 15.38, 2.63], ['b0', 29.13, 31.88]],
  },
  lowmere: {
    isle: [
      { id: 'i0', how: 'swim', x: 18.5, y: 31, r: 1.8, at: [18.5, 33.8], gift: 'p:breath' },
      { id: 'i1', how: 'swim', x: 34.5, y: 3.5, r: 1.8, at: [35.67, 6.32], gift: 'o1x4' }
    ],
    ledge: [
      { id: 'l0', how: 'glide', x: 4.1, y: 7.9, at: [10.63, 7.38], to: [6.88, 7.38], gift: 'seed1' }
    ],
    land: [25, 36.5],
    camp: [6.8, 31.6],
    two: [
      { id: 't0', how: 'signs', at: [3, 37.5], gift: 'egg:frillkin:2', plates: [[2.5, 39.5], [1.5, 36.5], [7, 39], [5.5, 37.5]] }
    ],
    nest: { at: [45.88, 33.88], sp: ['frillkin', 'pebblot', 'stiltern'] },
    pick: [['b1', 26.38, 1.88], ['b1', 42.88, 9.88], ['o1', 37.38, 33.88], ['b0', 14.13, 33.88]],
  },
  mirewalk: {
    isle: [
      { id: 'i0', how: 'swim', x: 12.5, y: 16, r: 1.8, at: [12.5, 18.8], gift: 'p:clover' },
      { id: 'i1', how: 'swim', x: 25.5, y: 27.5, r: 1.8, at: [25.5, 24.7], gift: 'o1x3 b1x3' },
      { id: 'i2', how: 'swim', x: 34, y: 15.5, r: 1.8, at: [34, 18.3], gift: 'seed1' }
    ],
    land: [22.5, 63.5],
    stash: [
      { id: 's0', how: 'melt', at: [26.88, 44.88], gift: 'b2x4 cake2' }
    ],
    camp: [35.1, 34.5],
    two: [
      { id: 't0', how: 'plates', at: [28.5, 64.5], gift: 'egg:wispkit:3', plates: [[26.5, 65.5], [30.5, 66]] }
    ],
    nest: { at: [23.38, 2.13] },
    pick: [['b1', 15.63, 4.63], ['b1', 17.63, 63.63], ['b1', 30.38, 2.13], ['o1', 19.13, 2.13], ['b2', 27.63, 5.13]],
  },
  russet: {
    door: [
      { id: 'd0', how: 'burn', x: 14, y: 42, r: 2.6, at: [17.43, 42.68], gift: 'p:book' }
    ],
    ledge: [
      { id: 'l0', how: 'lift', x: 9.9, y: 37.6, at: [4.63, 30.63], to: [4.63, 32.88], gift: 'o0x4 b2x2' }
    ],
    land: [10, 21.5],
    stash: [
      { id: 's0', how: 'push', at: [37.88, 12.88], gift: 'seed1' }
    ],
    camp: [31.5, 18.5],
    two: [
      { id: 't0', how: 'signs', at: [5, 5], gift: 'egg:cluckle:5', plates: [[4.5, 7], [4.5, 9], [6.5, 8], [8, 6.5]] }
    ],
    nest: { at: [46.88, 41.88], sp: ['gourdling', 'cluckle', 'strawling', 'glowbit'] },
    pick: [['b2', 50.63, 24.13], ['b2', 23.13, 4.63], ['o0', 48.63, 2.38], ['b0', 22.88, 29.38], ['o0', 36.63, 31.38]],
  },
  longacre: {
    door: [
      { id: 'd0', how: 'push', x: 42, y: 28.5, r: 2.6, at: [39.3, 30.31], gift: 'p:ember' },
      { id: 'd1', how: 'burn', x: 4.5, y: 41.5, r: 2.6, at: [6.8, 43.8], gift: 'b2x5' },
      { id: 'd2', how: 'spark', x: 44, y: 48, r: 2.6, at: [42.85, 50.77], gift: 'seed1 o0x3' }
    ],
    ledge: [
      { id: 'l0', how: 'lift', x: 41.6, y: 24.4, at: [39.14, 26.36], to: [40.38, 25.13], gift: 'cake3' }
    ],
    land: [23.5, 16.5],
    camp: [33.5, 29],
    two: [
      { id: 't0', how: 'hold', x: 4, y: 49.5, r: 2.2, at: [4.56, 52.3], gift: 'egg:tinnip:2', plates: [[5.56, 55.3]] }
    ],
    nest: { at: [9.13, 21.63] },
    pick: [['b2', 29.13, 67.38], ['b2', 24.63, 49.63], ['o0', 27.63, 2.38], ['o0', 14.38, 67.38], ['b0', 43.38, 66.13], ['b1', 43.38, 7.88]],
  },
  winterstair: {
    door: [
      { id: 'd0', how: 'burn', x: 4, y: 21.5, r: 2.2, at: [5.09, 24.13], gift: 'p:bell' },
      { id: 'd1', how: 'push', x: 39, y: 46.5, r: 1.6, at: [37.34, 47.61], gift: 'o1x5' },
      { id: 'd2', how: 'see', x: 3, y: 37.5, r: 1.6, at: [5.08, 38.89], gift: 'o2x2 seed1' }
    ],
    land: [19, 17],
    camp: [22.5, 34],
    two: [
      { id: 't0', how: 'plates', x: 3, y: 13.5, r: 1.6, at: [5.08, 14.89], gift: 'egg:snowlet:2', plates: [[7.58, 19.89], [8.58, 16.89]] }
    ],
    nest: { at: [32.38, 2.38] },
    pick: [['o1', 36.13, 18.88], ['o1', 15.88, 2.38], ['b1', 7.38, 53.63], ['o1', 36.13, 34.38], ['b1', 23.38, 46.38]],
  },
  hoarfell: {
    land: [37, 12.5],
    stash: [
      { id: 's0', how: 'burn', at: [38.38, 18.38], gift: 'p:glow' },
      { id: 's1', how: 'push', at: [18.38, 18.38], gift: 'o1x5' },
      { id: 's2', how: 'see', at: [51.63, 34.88], gift: 'o2x2' }
    ],
    camp: [38.5, 25.5],
    two: [
      { id: 't0', how: 'signs', at: [51.5, 45.5], gift: 'egg:orbitty:4', plates: [[48.5, 46.5], [50, 44.5], [52.5, 44], [51, 42.5]] }
    ],
    nest: { at: [6.63, 1.38], sp: ['snowlet', 'flipkin', 'flurret', 'glimjel'] },
    pick: [['o1', 22.88, 40.88], ['o1', 50.13, 1.38], ['o2', 4.88, 34.88], ['b1', 32.63, 1.88]],
  },
  deepstair: {
    door: [
      { id: 'd0', how: 'push', x: 35, y: 11.5, r: 2.6, at: [33.85, 14.27], gift: 'o2x3' },
      { id: 'd1', how: 'see', x: 5.5, y: 11, r: 2.6, at: [5.5, 14.25], gift: 'p:kindred' },
      { id: 'd2', how: 'melt', x: 38, y: 52.5, r: 2.6, at: [35.09, 54.44], gift: 'seed1 o0x4' }
    ],
    isle: [
      { id: 'i0', how: 'swim', x: 29.5, y: 22.5, r: 1.8, at: [29.5, 25.3], gift: 'cake3' }
    ],
    ledge: [
      { id: 'l0', how: 'lift', x: 4.1, y: 38.6, at: [5.99, 32.29], to: [4.38, 31.63], gift: 'o1x5' }
    ],
    camp: [20.5, 34],
    two: [
      { id: 't0', how: 'hold', x: 4.5, y: 50.5, r: 2.6, at: [7.41, 52.44], gift: 'egg:grubble:3', plates: [[10.41, 51.94]] }
    ],
    nest: { at: [18.38, 4.38] },
    pick: [['o0', 31.63, 37.88], ['o1', 23.13, 44.38], ['o2', 23.88, 14.63], ['o1', 29.38, 4.38], ['b1', 13.88, 40.38], ['o0', 11.13, 3.88]],
  },
  gloamdeep: {
    door: [
      { id: 'd0', how: 'melt', x: 3.5, y: 21.5, r: 2.2, at: [5.34, 23.34], gift: 'p:two' },
      { id: 'd1', how: 'spark', x: 50.5, y: 36.5, r: 1.9, at: [48.59, 37.78], gift: 'seed2' }
    ],
    isle: [
      { id: 'i0', how: 'swim', x: 34, y: 12.5, r: 1.2, at: [36.95, 12.5], gift: 'o2x3' }
    ],
    ledge: [
      { id: 'l0', how: 'lift', x: 49.6, y: 12.1, at: [37.86, 5.36], to: [36.63, 4.13], gift: 'o1x5 cake2' }
    ],
    camp: [21.5, 23.5],
    two: [
      { id: 't0', how: 'plates', x: 3.5, y: 36.5, r: 2.2, at: [5.34, 38.34], gift: 'egg:duskmote:0', plates: [[6.34, 40.84], [8.34, 40.84]] }
    ],
    nest: { at: [13.38, 5.38], sp: ['gloamoth', 'dinglet', 'barbet', 'puddlet'] },
    pick: [['o2', 43.13, 20.38], ['o1', 47.13, 5.88], ['b1', 11.38, 20.38], ['o1', 7.38, 6.38]],
  },
  crownstair: {
    isle: [
      { id: 'i0', how: 'glide', x: 41, y: 38, r: 1.8, at: [38.2, 38], gift: 'o2x4' },
      { id: 'i1', how: 'glide', x: 10.5, y: 35.5, r: 1.8, at: [10.5, 38.3], gift: 'seed2' },
      { id: 'i2', how: 'glide', x: 29, y: 47, r: 1.8, at: [29, 44.2], gift: 'b2x5' }
    ],
    land: [32, 40.5],
    stash: [
      { id: 's0', how: 'spark', at: [19.88, 4.88], gift: 'o2x3' }
    ],
    camp: [18, 24.5],
    two: [
      { id: 't0', how: 'plates', at: [21, 67], gift: 'egg:nimbud:5', plates: [[19, 67.5], [23, 68]] }
    ],
    nest: { at: [15.63, 50.88] },
    pick: [['o2', 30.63, 24.38], ['b2', 25.88, 14.63], ['o2', 23.88, 58.88], ['b1', 6.88, 50.88]],
  },
  crown: {
    ledge: [
      { id: 'l0', how: 'glide', x: 9.9, y: 22.1, at: [14.74, 11.79], to: [13.13, 11.13], gift: 'seed2' }
    ],
    land: [18, 13],
    camp: [25, 32],
    pick: [['o2', 31.38, 11.88], ['b2', 10.63, 24.88]],
  },
  glasshouse: {
    isle: [
      { id: 'i0', how: 'swim', x: 21, y: 26, r: 1.8, at: [21, 23.2], gift: 'seed1 b2x4' }
    ],
    stash: [
      { id: 's0', how: 'burn', at: [8.88, 3.88], gift: 'cake3' }
    ],
    camp: [14, 19],
    two: [
      { id: 't0', how: 'signs', at: [31.5, 5.5], gift: 'egg:sprigget:3', plates: [[28.5, 6.5], [30.5, 8.5], [32.5, 8.5], [35, 7]] }
    ],
    nest: { at: [31.38, 41.38] },
    pick: [['b0', 6.63, 41.38], ['b1', 33.88, 21.88], ['b2', 1.13, 12.38], ['b0', 18.88, 3.88], ['b2', 6.13, 23.38]],
  },
  windward: {
    isle: [
      { id: 'i0', how: 'swim', x: 26.5, y: 43, r: 1.8, at: [26.5, 40.2], gift: 'seed1 o1x3' },
      { id: 'i1', how: 'swim', x: 7, y: 24.5, r: 1.8, at: [7, 21.7], gift: 'cake3' }
    ],
    land: [27, 22.5],
    stash: [
      { id: 's0', how: 'push', at: [18.63, 1.88], gift: 'o1x5' },
      { id: 's1', how: 'spark', at: [30.13, 20.38], gift: 'b1x5' }
    ],
    camp: [31.5, 24.5],
    two: [
      { id: 't0', how: 'plates', at: [40.5, 38.5], gift: 'egg:brinelet:2', plates: [[38.5, 40], [42.5, 39.5]] }
    ],
    nest: { at: [46.88, 1.88] },
    pick: [['o1', 50.88, 20.38], ['b1', 31.38, 1.88], ['o0', 25.63, 13.38], ['b1', 39.38, 10.88], ['b2', 3.13, 17.13]],
  },
  kiln: {
    isle: [
      { id: 'i0', how: 'glide', x: 40.5, y: 24.5, r: 1.2, at: [39.56, 26.76], gift: 'seed1 o0x4' },
      { id: 'i1', how: 'glide', x: 31.5, y: 33.5, r: 1.2, at: [32.44, 35.76], gift: 'o0x6' }
    ],
    stash: [
      { id: 's0', how: 'melt', at: [5.13, 3.38], gift: 'o2x2 cake2' }
    ],
    camp: [18, 20.5],
    two: [
      { id: 't0', how: 'plates', at: [38, 6], gift: 'egg:coalkin:3', plates: [[36, 8.5], [40, 6]] }
    ],
    nest: { at: [3.63, 25.88] },
    pick: [['o0', 17.88, 3.38], ['o0', 7.88, 14.88], ['o0', 27.63, 25.63], ['o2', 24.88, 42.88], ['b2', 27.88, 3.38]],
  },
  fair: {
    land: [26.5, 14],
    stash: [
      { id: 's0', how: 'spark', at: [36.88, 1.88], gift: 'cake4' },
      { id: 's1', how: 'push', at: [29.63, 37.13], gift: 'b2x5' }
    ],
    camp: [28, 28.5],
    two: [
      { id: 't0', how: 'signs', at: [42, 40.5], gift: 'egg:glimjel:3', plates: [[39, 41.5], [40.5, 39.5], [38.5, 39.5], [38.5, 37.5]] }
    ],
    pick: [['b0', 16.88, 1.88], ['b2', 7.13, 35.88], ['b1', 3.13, 1.88]],
  },
  ebb: {
    door: [
      { id: 'd0', how: 'see', x: 25.5, y: 37.5, r: 1.9, at: [23.7, 39.3], gift: 'o2x4' },
      { id: 'd1', how: 'push', x: 12, y: 54, r: 1.9, at: [14.33, 55.56], gift: 'seed2' },
      { id: 'd2', how: 'burn', x: 43, y: 22.5, r: 1.6, at: [41.13, 23.75], gift: 'o1x6' }
    ],
    isle: [
      { id: 'i0', how: 'swim', x: 31.5, y: 8.5, r: 1.8, at: [31.5, 11.3], gift: 'o2x3 cake2' },
      { id: 'i1', how: 'swim', x: 38.5, y: 36, r: 1.8, at: [35.51, 35.41], gift: 'seed1' }
    ],
    land: [13, 35],
    camp: [25, 31],
    two: [
      { id: 't0', how: 'hold', x: 33.5, y: 57.5, r: 1.9, at: [31.59, 58.78], gift: 'egg:flipkin:3', plates: [[29.09, 59.78]] }
    ],
    nest: { at: [9.13, 1.63] },
    pick: [['o1', 17.38, 13.63], ['o2', 41.88, 1.63], ['b1', 12.63, 30.38], ['o1', 26.13, 1.63], ['b1', 5.13, 10.63]],
  },
  moonhouse: {
    isle: [
      { id: 'i0', how: 'glide', x: 12.5, y: 5, r: 1.8, at: [12.5, 7.8], gift: 'seed2' }
    ],
    land: [24, 18.5],
    camp: [18.5, 12.5],
    pick: [['o2', 14.63, 23.63], ['b1', 27.88, 18.63]],
  },
  highwood: {
    isle: [
      { id: 'i0', how: 'glide', x: 20, y: 32, r: 1.8, at: [20, 29.2], gift: 'seed1 b1x4' },
      { id: 'i1', how: 'glide', x: 40, y: 33.5, r: 1.8, at: [40, 30.7], gift: 'egg:figlet:2' }
    ],
    land: [24.5, 21.5],
    stash: [
      { id: 's0', how: 'burn', at: [6.63, 13.13], gift: 'b0x6' }
    ],
    camp: [23.5, 20.5],
    nest: { at: [22.63, 7.88], sp: ['skimlet', 'figlet', 'cindle', 'hushowl'] },
    pick: [['b0', 14.38, 12.63], ['b1', 30.88, 25.13], ['b2', 18.63, 23.13]],
  },
  underleaf: {
    door: [
      { id: 'd0', how: 'melt', x: 25, y: 40, r: 2.2, at: [23.42, 42.37], gift: 'seed1 b0x4' },
      { id: 'd1', how: 'push', x: 42.5, y: 37.5, r: 1.6, at: [40.63, 38.75], gift: 'o0x5' },
      { id: 'd2', how: 'see', x: 3, y: 17, r: 1.6, at: [3.96, 19.31], gift: 'o2x2' }
    ],
    isle: [
      { id: 'i0', how: 'swim', x: 6.5, y: 25, r: 1.2, at: [5.14, 22.96], gift: 'cake3' }
    ],
    camp: [22, 24],
    two: [
      { id: 't0', how: 'hold', x: 43, y: 8.5, r: 1.6, at: [41.13, 9.75], gift: 'egg:dawdlet:2', plates: [[41.13, 12.75]] }
    ],
    nest: { at: [16.88, 1.88] },
    pick: [['b0', 5.63, 55.38], ['b0', 5.63, 39.63], ['b1', 30.38, 1.88], ['o0', 35.38, 51.63], ['b2', 5.63, 1.88]],
  },
  mendery: {
    door: [
      { id: 'd0', how: 'melt', x: 12, y: 6.5, r: 2.6, at: [10.85, 9.27], gift: 'o0x5' },
      { id: 'd1', how: 'spark', x: 34, y: 6.5, r: 2.6, at: [34, 9.75], gift: 'seed1 o1x3' }
    ],
    land: [24.5, 12],
    camp: [20.5, 20],
    two: [
      { id: 't0', how: 'signs', x: 5.5, y: 6.5, r: 2.6, at: [5.5, 9.75], gift: 'egg:thimblet:3', plates: [[4.5, 12.25], [5, 14.25], [7, 14.25], [9, 14.25]] }
    ],
    nest: { at: [7.38, 37.38], sp: ['windlet', 'scrumble', 'thimblet', 'winklet'] },
    pick: [['o0', 40.13, 32.88], ['b0', 33.88, 23.38], ['o1', 25.88, 29.63], ['b2', 20.13, 11.38]],
  },
  tangle: {
    land: [21.5, 11.5],
    stash: [
      { id: 's0', how: 'melt', at: [39.38, 9.38], gift: 'o0x4 b2x2' },
      { id: 's1', how: 'burn', at: [13.88, 28.88], gift: 'seed1' },
      { id: 's2', how: 'push', at: [9.88, 54.88], gift: 'o2x3' }
    ],
    camp: [27, 26.5],
    two: [
      { id: 't0', how: 'plates', at: [40.5, 5], gift: 'egg:winklet:4', plates: [[38, 7], [42, 4]] }
    ],
    nest: { at: [7.88, 2.88] },
    pick: [['b0', 33.13, 51.38], ['o0', 40.13, 38.38], ['b2', 17.13, 15.38], ['o1', 5.38, 41.38], ['b1', 5.13, 17.88]],
  },
  drizzle: {
    land: [16.5, 5],
    stash: [
      { id: 's0', how: 'spark', at: [24.13, 26.63], gift: 'b1x6' },
      { id: 's1', how: 'push', at: [34.63, 2.13], gift: 'seed1' },
      { id: 's2', how: 'see', at: [6.38, 2.13], gift: 'o1x4' }
    ],
    camp: [22.5, 17],
    two: [
      { id: 't0', how: 'signs', at: [3.5, 6], gift: 'egg:dribblet:4', plates: [[3, 8], [2.5, 10], [5, 9], [6.5, 7.5]] }
    ],
    nest: { at: [34.38, 39.63] },
    pick: [['b1', 1.38, 23.38], ['b1', 21.88, 2.13], ['o1', 13.88, 29.38], ['b1', 34.88, 11.38]],
  },
  kitesend: {
    camp: [25, 28.8],
    land: [19, 31.4],
    nest: { at: [30.4, 22], sp: ['kitelet', 'skimlet', 'hushowl', 'nimbud'] },
    pick: [['b2', 8.4, 28.2], ['b1', 30, 28], ['o1', 13, 17.2]],
  },
  kettle: {
    camp: [11.6, 29.6],
    land: [18, 31.4],
    nest: { at: [26.6, 30], sp: ['nimbud', 'glowbit', 'dribblet', 'puddlet'] },
    pick: [['b0', 7.6, 19.6], ['b1', 24, 30.4], ['o0', 27.6, 12.6]],
  },
  hooks: {
    camp: [22, 26.4],
    land: [17, 29.2],
    nest: { at: [25.4, 20.8], sp: ['duskmote', 'glimjel', 'gloamoth', 'winklet'] },
    pick: [['o2', 8.4, 26.6], ['b1', 6.8, 15.4], ['o2', 26.4, 12]],
  },
};
