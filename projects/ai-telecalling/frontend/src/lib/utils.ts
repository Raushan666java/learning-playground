import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

/** Format a number in Indian numbering system (lakhs/crores). */
export function formatINR(value: number, digits = 0): string {
  const n = Number(value) || 0
  const formatter = new Intl.NumberFormat('en-IN', {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  })
  return formatter.format(n)
}

/** Prefix a rupee symbol to a formatted INR value. */
export function rupee(value: number, digits = 0): string {
  return `₹${formatINR(value, digits)}`
}
