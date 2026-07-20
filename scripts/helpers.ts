export function splitArray<T>(arr: T[], size: number): T[][] {
    const result: T[][] = []
    for (let i = 0; i < arr.length; i += size) {
        result.push(arr.slice(i, i + size))
    }
    return result
}

export function deepClone<T>(obj: T): T {
    return JSON.parse(JSON.stringify(obj))
}

export function timer<T>(fn: () => T): { result: T; ms: number } {
    const start = performance.now()
    const result = fn()
    return { result, ms: +(performance.now() - start).toFixed(2) }
}

export function shuffle<T>(arr: T[]): T[] {
    const a = [...arr]
    for (let i = a.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]]
    }
    return a
}

export function metrics(yTrue: number[], yPred: number[]) {
    const mse = yTrue.reduce((s, y, i) => s + (y - yPred[i]) ** 2, 0) / yTrue.length
    const rmse = Math.sqrt(mse)
    const mae = yTrue.reduce((s, y, i) => s + Math.abs(y - yPred[i]), 0) / yTrue.length
    return { mse: +mse.toFixed(4), rmse: +rmse.toFixed(4), mae: +mae.toFixed(4) }
}
