// QR Scanner Manager
class QRScannerManager {
    constructor() {
        this.html5QrCode = null;
        this.isScanning = false;
        this.onScanSuccess = null;
    }

    init(onScanCallback) {
        this.onScanSuccess = onScanCallback;
        this.setupEventListeners();
    }

    setupEventListeners() {
        document.getElementById('startScanBtn')?.addEventListener('click', () => {
            this.startScanning();
        });

        document.getElementById('stopScanBtn')?.addEventListener('click', () => {
            this.stopScanning();
        });
    }

    async startScanning() {
        const startBtn = document.getElementById('startScanBtn');
        const stopBtn = document.getElementById('stopScanBtn');
        const readerElement = document.getElementById('qrReader');

        if (!readerElement) return;

        try {
            // Initialize Html5Qrcode if not already done
            if (!this.html5QrCode) {
                this.html5QrCode = new Html5Qrcode("qrReader");
            }

            // Show loading state
            startBtn.disabled = true;
            startBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Starting...';

            // Start scanning
            await this.html5QrCode.start(
                { facingMode: "environment" }, // Use back camera
                {
                    fps: 10,    // Scans per second
                    qrbox: { width: 250, height: 250 }  // Scanning box size
                },
                (decodedText, decodedResult) => {
                    // QR Code detected!
                    console.log('QR Code detected:', decodedText);
                    this.handleScanSuccess(decodedText);
                },
                (errorMessage) => {
                    // Handle scan error (can be ignored, happens frequently)
                    // console.log('Scan error:', errorMessage);
                }
            );

            this.isScanning = true;
            startBtn.classList.add('hidden');
            stopBtn.classList.remove('hidden');

        } catch (error) {
            console.error('Failed to start camera:', error);
            
            // Reset button state
            startBtn.disabled = false;
            startBtn.innerHTML = '<i class="fas fa-camera"></i> Start Camera';

            // Show error to user
            this.showError('Failed to access camera. Please check permissions.');
        }
    }

    async stopScanning() {
        const startBtn = document.getElementById('startScanBtn');
        const stopBtn = document.getElementById('stopScanBtn');

        if (this.html5QrCode && this.isScanning) {
            try {
                await this.html5QrCode.stop();
                this.isScanning = false;
                
                stopBtn.classList.add('hidden');
                startBtn.classList.remove('hidden');
                startBtn.disabled = false;
                startBtn.innerHTML = '<i class="fas fa-camera"></i> Start Camera';
            } catch (error) {
                console.error('Failed to stop camera:', error);
            }
        }
    }

    async handleScanSuccess(qrCodeData) {
        // Stop scanning
        await this.stopScanning();

        // Auto-fill the input field
        const inputField = document.getElementById('qrCodeInput');
        if (inputField) {
            inputField.value = qrCodeData;
        }

        // Trigger the callback if provided
        if (this.onScanSuccess) {
            this.onScanSuccess(qrCodeData);
        }

        // Show success message
        this.showSuccess('QR Code scanned successfully!');
    }

    showSuccess(message) {
        const readerElement = document.getElementById('qrReader');
        if (readerElement) {
            const successDiv = document.createElement('div');
            successDiv.className = 'qr-success-message';
            successDiv.innerHTML = `<i class="fas fa-check-circle"></i> ${message}`;
            readerElement.appendChild(successDiv);

            setTimeout(() => {
                successDiv.remove();
            }, 3000);
        }
    }

    showError(message) {
        alert(message); // Simple error display
    }

    async cleanup() {
        if (this.isScanning) {
            await this.stopScanning();
        }
        if (this.html5QrCode) {
            await this.html5QrCode.clear();
            this.html5QrCode = null;
        }
    }
}

// Global QR scanner instance
const qrScanner = new QRScannerManager();

