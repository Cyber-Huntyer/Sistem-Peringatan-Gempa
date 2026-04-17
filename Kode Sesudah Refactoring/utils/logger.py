from abc import ABC, abstractmethod
from datetime import datetime

class ILogger(ABC):
    """Interface abstrak untuk layanan pencatatan log.

    Mendefinisikan kontrak minimal untuk mencatat pesan dengan level INFO dan ERROR.
    Implementasi konkret harus menyediakan cara penyampaian log (file, console, dll).
    """

    @abstractmethod
    def info(self, pesan: str) -> None:
        """Catat pesan level informasi.

        Args:
            pesan (str): Pesan yang ingin dicatat.
        """
        pass

    @abstractmethod
    def error(self, pesan: str) -> None:
        """Catat pesan level error.

        Args:
            pesan (str): Pesan kesalahan yang ingin dicatat.
        """
        pass

class FileLogger(ILogger):
    """Implementasi logger yang menulis pesan ke file teks.

    Setiap entri log dilengkapi timestamp otomatis dan prefix level [INFO] / [ERROR].
    File akan dibuat atau dilanjutkan jika sudah ada.
    """

    def __init__(self, file: str):
        """Inisialisasi logger dengan path file tujuan.

        Args:
            file (str): Path file teks untuk menyimpan log (misal: "system.log").
        """
        self.__file = file

    def info(self, pesan: str) -> None:
        """Catat pesan INFO ke file dengan format timestamp.

        Format: [YYYY-MM-DD HH:MM:SS] [INFO] pesan
        """
        self._write(f"[INFO] {pesan}")

    def error(self, pesan: str) -> None:
        """Catat pesan ERROR ke file dengan format timestamp.

        Format: [YYYY-MM-DD HH:MM:SS] [ERROR] pesan
        """
        self._write(f"[ERROR] {pesan}")

    def _write(self, pesan: str) -> None:
        """Tuliskan pesan lengkap ke file dengan timestamp.

        Args:
            pesan (str): Pesan yang sudah mengandung prefix level.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.__file, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {pesan}\n")

class ConsoleLogger(ILogger):
    """Implementasi logger yang menampilkan pesan ke konsol (stdout).

    Cocok untuk development dan debugging langsung.
    """

    def info(self, pesan: str) -> None:
        """Tampilkan pesan INFO ke konsol.

        Format: [INFO] pesan
        """
        print(f"[INFO] {pesan}")

    def error(self, pesan: str) -> None:
        """Tampilkan pesan ERROR ke konsol.

        Format: [ERROR] pesan
        """
        print(f"[ERROR] {pesan}")

class MultiLogger(ILogger):
    """Logger gabungan yang meneruskan pesan ke beberapa logger sekaligus.

    Memungkinkan pencatatan simultan ke file dan konsol tanpa mengubah kode pemanggil.
    """

    def __init__(self, file_logger: FileLogger, console_logger: ConsoleLogger):
        """Inisialisasi dengan dua logger target.

        Args:
            file_logger (FileLogger): Logger untuk output file.
            console_logger (ConsoleLogger): Logger untuk output konsol.
        """
        self.__file_logger = file_logger
        self.__console_logger = console_logger

    def info(self, pesan: str) -> None:
        """Catat pesan INFO ke file dan konsol.

        Args:
            pesan (str): Pesan yang ingin dicatat.
        """
        self.__file_logger.info(pesan)
        self.__console_logger.info(pesan)

    def error(self, pesan: str) -> None:
        """Catat pesan ERROR ke file dan konsol.

        Args:
            pesan (str): Pesan kesalahan yang ingin dicatat.
        """
        self.__file_logger.error(pesan)
        self.__console_logger.error(pesan)