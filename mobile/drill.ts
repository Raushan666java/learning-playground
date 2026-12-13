export function trace(numbers: number[]) {
  if (!numbers.length) throw Error('Empty drill');
  let carry = 0;
  let best = -Infinity;
  const steps = numbers.map(n => {
    carry = Math.max(0, carry) + n;
    best = Math.max(best, carry);
    return carry;
  });
  return {best, steps};
}
