// Linear Regression from scratch using Normal Equation

class LinearRegression {
    private weights: number[] = []
    private bias = 0

    fit(X: number[][], y: number[]): void {
        const n = X.length
        const m = X[0].length
        const Xt = this.transpose(X)
        const XtX = this.multiply(Xt, X)
        const XtXinv = this.inverse(XtX)
        const Xty = this.multiplyVec(Xt, y)
        const theta = this.multiplyMatVec(XtXinv, Xty)

        this.bias = theta[0]
        this.weights = theta.slice(1)
    }

    predict(X: number[][]): number[] {
        return X.map(row =>
            row.reduce((sum, x, i) => sum + x * this.weights[i], this.bias)
        )
    }

    private transpose(m: number[][]): number[][] {
        return m[0].map((_, i) => m.map(r => r[i]))
    }

    private multiply(a: number[][], b: number[][]): number[][] {
        const res: number[][] = Array.from({ length: a.length }, () => Array(b[0].length).fill(0))
        for (let i = 0; i < a.length; i++)
            for (let j = 0; j < b[0].length; j++)
                for (let k = 0; k < b.length; k++)
                    res[i][j] += a[i][k] * b[k][j]
        return res
    }

    private inverse(m: number[][]): number[][] {
        const n = m.length
        const aug = m.map((row, i) => [...row, ...Array(n).fill(0).map((_, j) => i === j ? 1 : 0)])
        for (let col = 0; col < n; col++) {
            let maxRow = col
            for (let row = col + 1; row < n; row++)
                if (Math.abs(aug[row][col]) > Math.abs(aug[maxRow][col])) maxRow = row;
            [aug[col], aug[maxRow]] = [aug[maxRow], aug[col]]
            const pivot = aug[col][col]
            for (let j = 0; j < 2 * n; j++) aug[col][j] /= pivot
            for (let row = 0; row < n; row++) {
                if (row === col) continue
                const factor = aug[row][col]
                for (let j = 0; j < 2 * n; j++) aug[row][j] -= factor * aug[col][j]
            }
        }
        return aug.map(r => r.slice(n))
    }

    private multiplyVec(a: number[][], b: number[]): number[] {
        return a.map(row => row.reduce((s, v, i) => s + v * b[i], 0))
    }

    private multiplyMatVec(a: number[][], b: number[]): number[] {
        return a.map(row => row.reduce((s, v, i) => s + v * b[i], 0))
    }
}

// Example
const X = [[1, 1], [1, 2], [1, 3], [1, 4]]
const y = [2, 3, 4, 5]
const model = new LinearRegression()
model.fit(X, y)
console.log(model.predict([[1, 5]])) // ~6
