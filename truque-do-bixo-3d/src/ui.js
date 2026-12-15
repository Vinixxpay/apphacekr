export const TIGER4=['3285','0786','5487','9188'];
export const TIGER8=[...TIGER4,'1685','3986','6287','8588'];
export const LION8=['1261','3462','5663','7864','9061','2362','4563','6764'];
export const LION_NEW=['1161','2862','4963','7064','8261','9362','0563','1764'];
export function uiState(t){return {animal:t<16.4?null:t<28.4?'Tigre':'Leão',quantity:t<24.2?4:8,numbers:t<16.4?[]:t<24.2?TIGER4:t<28.4?TIGER8:t<35.1?LION8:LION_NEW,toast:t>=39.9&&t<42.1,share:t>=44.3&&t<48};}
