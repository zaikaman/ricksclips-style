// Story-owned textures (coordinator). Each entry: name: () => canvas.
export const T = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
export const TEX = {};
