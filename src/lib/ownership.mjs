// Inputs are whole months and integer US cents. Compare from today.
export const sample = {
  months:24, repair:10000, keepResale:3000, keepFees:0, keepInsurance:0, keepInterest:0,
  purchase:60000, sale:15000, newResale:22000, newFees:0, newInsurance:0, newInterest:0,
};

export function compareCosts(v) {
  for (const key of Object.keys(sample)) {
    if (!Number.isSafeInteger(v[key]) || v[key]<0 || v[key]>100000000) throw RangeError(key);
  }
  if (v.months<1 || v.months>120) throw RangeError('months');
  const keep=v.repair+v.keepFees+v.keepInsurance+v.keepInterest-v.keepResale;
  const replace=v.purchase+v.newFees+v.newInsurance+v.newInterest-v.sale-v.newResale;
  const difference=replace-keep;
  return {keep,replace,difference,monthly:difference/v.months,
    breakEven:v.repair+difference,
    lowerKeep:difference-Math.round(v.keepResale/5),
    lowerNew:difference+Math.round(v.newResale/5)};

}
export function money(cents) {
  return (cents<0?'-':'')+'$'+(Math.abs(cents)/100).toFixed(2);
}
