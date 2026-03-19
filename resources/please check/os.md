[KIẾN THỨC HAY] 📘 Linux Kernel Architecture
🚀 1. Introduction (Giới thiệu)
• Linux Kernel là core của hệ điều hành Linux.
• Kernel hoạt động như một bridge giữa hardware và software applications.
• Kernel chịu trách nhiệm quản lý processes, memory, devices, và system calls.
🛠️ 2. Core Responsibilities (Nhiệm vụ cốt lõi)
• Process Management — xử lý việc creation, scheduling, và termination của các process.
• Memory Management — quản lý việc cấp phát virtual memory và physical memory.
• File System Management — cung cấp truy cập file và directory thông qua Virtual File System (VFS).
• Device Management — giao tiếp với hardware thông qua device drivers.
• Network Management — quản lý network protocols và interfaces.
• System Calls — cung cấp interfaces để user-space programs tương tác với kernel.
🔁 3. Kernel Modes (Chế độ hoạt động của Kernel)
• User Mode: nơi applications chạy với quyền truy cập hạn chế.
• Kernel Mode: kernel chạy với toàn quyền truy cập đến system resources.
• Việc chuyển đổi giữa hai chế độ xảy ra qua system calls và interrupts.
🧩 4. Major Components (Các thành phần chính)
1️⃣ Process Scheduler
• Quản lý thứ tự thực thi của process.
• Cân bằng tải CPU để đạt hiệu năng.
• Ví dụ thuật toán: CFS (Completely Fair Scheduler).
2️⃣ Memory Manager
• Xử lý paging, swapping, và memory allocation.
• Quản lý physical và virtual memory.
• Áp dụng demand paging để tối ưu.
3️⃣ Virtual File System (VFS)
• Cung cấp common interface cho nhiều file system khác nhau.
• Hỗ trợ ext4, FAT, NTFS, v.v.
• Cung cấp các system calls: open(), read(), write().
4️⃣ Device Drivers
• Cho phép kernel giao tiếp với hardware devices.
• Mỗi loại thiết bị (block, character, network) có driver interface riêng.
• Thiết bị thường được đại diện bằng các entry trong /dev.
5️⃣ Network Stack
• Triển khai giao thức TCP/IP, UDP, ...
• Xử lý truyền dữ liệu giữa applications và physical network.
• Sử dụng sockets để giao tiếp.
6️⃣ System Call Interface (SCI)
• Là gateway giữa user-space applications và kernel-space operations.
• Chuyển đổi API requests (ví dụ printf, fork) thành kernel-level tasks.
🧭 5. Kernel Types (Các loại Kernel)
• Monolithic Kernel — toàn bộ services chạy trong kernel space → hiệu năng cao. (Ví dụ: Linux)
• Microkernel — chỉ giữ phần lõi tối thiểu; hầu hết services chạy ở user space. (Ví dụ: Minix)
• Hybrid Kernel — kết hợp hai mô hình để linh hoạt hơn. (Ví dụ: Windows, macOS)
🔌 6. Boot Process Overview (Tổng quan quá trình khởi động)
• BIOS/UEFI khởi tạo hardware.
• Bootloader (ví dụ GRUB) load kernel vào memory.
• Kernel khởi tạo devices, mount root file system, và chạy init.
• Hệ thống chuyển sang user space và bắt đầu các essential services.
🔗 7. Interprocess Communication (IPC)
Các cơ chế giúp process giao tiếp và đồng bộ:
• Pipes
• Message Queues
• Shared Memory
• Semaphores
• Signals
🧩➕ 8. Kernel Modules
• Là các dynamically loadable components mở rộng tính năng kernel.
• Thường dùng cho device drivers, file systems, hoặc system features.
• Các lệnh quản lý: insmod (load module), rmmod (remove module), lsmod (list loaded modules).
🔒 9. Security and Permissions
• Dùng User ID (UID) và Group ID (GID) để kiểm soát truy cập.
• Thi hành quyền thông qua file mode (read, write, execute).
• Hỗ trợ cơ chế bảo mật nâng cao: SELinux, AppArmor.
🌟 10. Tip (Tổng kết)
• Linux Kernel là modular, stable, và scalable.
• Quản lý hiệu quả hardware, memory, processes, và communication.
• Là open-source, nên dễ customize, tune performance, và phát triển bởi cộng đồng.