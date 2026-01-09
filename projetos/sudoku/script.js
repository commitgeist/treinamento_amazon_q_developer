class SudokuGame {
    constructor() {
        this.grid = Array(9).fill().map(() => Array(9).fill(0));
        this.solution = Array(9).fill().map(() => Array(9).fill(0));
        this.selectedCell = null;
        this.timer = 0;
        this.timerInterval = null;
        this.isPaused = false;
        this.difficulty = 'medium';
        
        this.initializeElements();
        this.bindEvents();
        this.newGame();
    }

    initializeElements() {
        this.gridElement = document.getElementById('sudoku-grid');
        this.timerElement = document.getElementById('timer');
        this.difficultySelect = document.getElementById('difficulty');
        this.messageElement = document.getElementById('message');
        
        this.newGameBtn = document.getElementById('new-game');
        this.pauseBtn = document.getElementById('pause-resume');
        this.resetBtn = document.getElementById('reset');
        this.hintBtn = document.getElementById('hint');
        
        this.numberBtns = document.querySelectorAll('.number-btn');
    }

    bindEvents() {
        this.newGameBtn.addEventListener('click', () => this.newGame());
        this.pauseBtn.addEventListener('click', () => this.togglePause());
        this.resetBtn.addEventListener('click', () => this.resetGame());
        this.hintBtn.addEventListener('click', () => this.giveHint());
        
        this.difficultySelect.addEventListener('change', (e) => {
            this.difficulty = e.target.value;
            this.newGame();
        });

        this.numberBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const number = parseInt(e.target.dataset.number);
                this.inputNumber(number);
            });
        });

        document.addEventListener('keydown', (e) => {
            if (this.isPaused) return;
            
            if (e.key >= '1' && e.key <= '9') {
                this.inputNumber(parseInt(e.key));
            } else if (e.key === 'Delete' || e.key === 'Backspace') {
                this.inputNumber(0);
            }
        });
    }

    createGrid() {
        this.gridElement.innerHTML = '';
        
        for (let row = 0; row < 9; row++) {
            for (let col = 0; col < 9; col++) {
                const cell = document.createElement('input');
                cell.type = 'text';
                cell.className = 'cell';
                cell.maxLength = 1;
                cell.dataset.row = row;
                cell.dataset.col = col;
                
                cell.addEventListener('click', () => this.selectCell(row, col));
                cell.addEventListener('input', (e) => {
                    const value = parseInt(e.target.value) || 0;
                    if (value >= 1 && value <= 9) {
                        this.inputNumber(value);
                    } else {
                        e.target.value = '';
                    }
                });
                
                this.gridElement.appendChild(cell);
            }
        }
    }

    generateSudoku() {
        // Limpa o grid
        this.grid = Array(9).fill().map(() => Array(9).fill(0));
        this.solution = Array(9).fill().map(() => Array(9).fill(0));
        
        // Gera uma solução válida
        this.fillGrid(this.solution);
        
        // Copia a solução para o grid de jogo
        for (let i = 0; i < 9; i++) {
            for (let j = 0; j < 9; j++) {
                this.grid[i][j] = this.solution[i][j];
            }
        }
        
        // Remove números baseado na dificuldade
        const cellsToRemove = this.getCellsToRemove();
        this.removeNumbers(cellsToRemove);
    }

    fillGrid(grid) {
        const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9];
        
        for (let row = 0; row < 9; row++) {
            for (let col = 0; col < 9; col++) {
                if (grid[row][col] === 0) {
                    this.shuffle(numbers);
                    
                    for (let num of numbers) {
                        if (this.isValidMove(grid, row, col, num)) {
                            grid[row][col] = num;
                            
                            if (this.fillGrid(grid)) {
                                return true;
                            }
                            
                            grid[row][col] = 0;
                        }
                    }
                    return false;
                }
            }
        }
        return true;
    }

    shuffle(array) {
        for (let i = array.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [array[i], array[j]] = [array[j], array[i]];
        }
    }

    getCellsToRemove() {
        const difficulties = {
            easy: 40,
            medium: 50,
            hard: 60
        };
        return difficulties[this.difficulty];
    }

    removeNumbers(count) {
        const positions = [];
        for (let i = 0; i < 9; i++) {
            for (let j = 0; j < 9; j++) {
                positions.push([i, j]);
            }
        }
        
        this.shuffle(positions);
        
        for (let i = 0; i < count; i++) {
            const [row, col] = positions[i];
            this.grid[row][col] = 0;
        }
    }

    isValidMove(grid, row, col, num) {
        // Verifica linha
        for (let j = 0; j < 9; j++) {
            if (grid[row][j] === num) return false;
        }
        
        // Verifica coluna
        for (let i = 0; i < 9; i++) {
            if (grid[i][col] === num) return false;
        }
        
        // Verifica quadrante 3x3
        const startRow = Math.floor(row / 3) * 3;
        const startCol = Math.floor(col / 3) * 3;
        
        for (let i = startRow; i < startRow + 3; i++) {
            for (let j = startCol; j < startCol + 3; j++) {
                if (grid[i][j] === num) return false;
            }
        }
        
        return true;
    }

    updateDisplay() {
        const cells = this.gridElement.querySelectorAll('.cell');
        
        cells.forEach((cell, index) => {
            const row = Math.floor(index / 9);
            const col = index % 9;
            const value = this.grid[row][col];
            
            cell.value = value === 0 ? '' : value;
            cell.className = 'cell';
            
            // Marca células dadas (não editáveis)
            if (this.isGivenCell(row, col)) {
                cell.classList.add('given');
                cell.readOnly = true;
            } else {
                cell.readOnly = false;
            }
            
            // Destaca célula selecionada
            if (this.selectedCell && this.selectedCell.row === row && this.selectedCell.col === col) {
                cell.classList.add('selected');
            }
            
            // Verifica erros
            if (value !== 0 && !this.isValidMove(this.getGridWithoutCell(row, col), row, col, value)) {
                cell.classList.add('error');
            }
        });
    }

    getGridWithoutCell(excludeRow, excludeCol) {
        const tempGrid = this.grid.map(row => [...row]);
        tempGrid[excludeRow][excludeCol] = 0;
        return tempGrid;
    }

    isGivenCell(row, col) {
        return this.originalGrid && this.originalGrid[row][col] !== 0;
    }

    selectCell(row, col) {
        if (this.isPaused) return;
        
        this.selectedCell = { row, col };
        this.updateDisplay();
        this.highlightRelated(row, col);
    }

    highlightRelated(row, col) {
        const cells = this.gridElement.querySelectorAll('.cell');
        
        cells.forEach((cell, index) => {
            const cellRow = Math.floor(index / 9);
            const cellCol = index % 9;
            
            // Destaca linha, coluna e quadrante
            if (cellRow === row || cellCol === col || 
                (Math.floor(cellRow / 3) === Math.floor(row / 3) && 
                 Math.floor(cellCol / 3) === Math.floor(col / 3))) {
                cell.classList.add('highlight');
            }
        });
    }

    inputNumber(number) {
        if (!this.selectedCell || this.isPaused) return;
        
        const { row, col } = this.selectedCell;
        
        if (this.isGivenCell(row, col)) return;
        
        this.grid[row][col] = number;
        this.updateDisplay();
        
        if (this.checkWin()) {
            this.stopTimer();
            this.messageElement.textContent = 'Parabéns! Você completou o Sudoku!';
        }
    }

    checkWin() {
        for (let row = 0; row < 9; row++) {
            for (let col = 0; col < 9; col++) {
                if (this.grid[row][col] === 0 || 
                    this.grid[row][col] !== this.solution[row][col]) {
                    return false;
                }
            }
        }
        return true;
    }

    giveHint() {
        if (!this.selectedCell || this.isPaused) return;
        
        const { row, col } = this.selectedCell;
        
        if (this.isGivenCell(row, col)) {
            this.messageElement.textContent = 'Esta célula já está preenchida!';
            return;
        }
        
        this.grid[row][col] = this.solution[row][col];
        this.updateDisplay();
        this.messageElement.textContent = 'Dica aplicada!';
        
        setTimeout(() => {
            this.messageElement.textContent = '';
        }, 2000);
    }

    newGame() {
        this.stopTimer();
        this.generateSudoku();
        this.originalGrid = this.grid.map(row => [...row]);
        this.createGrid();
        this.updateDisplay();
        this.selectedCell = null;
        this.timer = 0;
        this.isPaused = false;
        this.pauseBtn.textContent = 'Pausar';
        this.gridElement.classList.remove('paused');
        this.messageElement.textContent = '';
        this.startTimer();
    }

    resetGame() {
        if (this.originalGrid) {
            this.grid = this.originalGrid.map(row => [...row]);
            this.updateDisplay();
            this.timer = 0;
            this.updateTimerDisplay();
            this.messageElement.textContent = 'Jogo reiniciado!';
            
            setTimeout(() => {
                this.messageElement.textContent = '';
            }, 2000);
        }
    }

    togglePause() {
        if (this.isPaused) {
            this.isPaused = false;
            this.pauseBtn.textContent = 'Pausar';
            this.gridElement.classList.remove('paused');
            this.startTimer();
        } else {
            this.isPaused = true;
            this.pauseBtn.textContent = 'Continuar';
            this.gridElement.classList.add('paused');
            this.stopTimer();
        }
    }

    startTimer() {
        this.timerInterval = setInterval(() => {
            this.timer++;
            this.updateTimerDisplay();
        }, 1000);
    }

    stopTimer() {
        if (this.timerInterval) {
            clearInterval(this.timerInterval);
            this.timerInterval = null;
        }
    }

    updateTimerDisplay() {
        const minutes = Math.floor(this.timer / 60);
        const seconds = this.timer % 60;
        this.timerElement.textContent = 
            `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
    }
}

// Inicializa o jogo quando a página carrega
document.addEventListener('DOMContentLoaded', () => {
    new SudokuGame();
});