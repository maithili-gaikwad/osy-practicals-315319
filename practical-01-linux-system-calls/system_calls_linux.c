#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/utsname.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    struct utsname sysinfo;
    if (uname(&sysinfo) == 0) {
        printf("System: %s | Node: %s | Release: %s | Machine: %s\n",
               sysinfo.sysname, sysinfo.nodename, sysinfo.release, sysinfo.machine);
    }

    int fd = open("syscall_sample.txt", O_CREAT | O_RDWR | O_TRUNC, 0644);
    if (fd < 0) {
        perror("open");
        exit(1);
    }
    const char *text = "Linux System Call Verification\n";
    write(fd, text, strlen(text));
    close(fd);

    struct stat st;
    if (stat("syscall_sample.txt", &st) == 0) {
        printf("stat(): file size = %ld bytes, inode = %lu\n",
               (long)st.st_size, (unsigned long)st.st_ino);
    }

    int pfd[2];
    if (pipe(pfd) < 0) {
        perror("pipe");
        exit(1);
    }

    pid_t pid = fork();
    if (pid == 0) {
        close(pfd[0]);
        const char *msg = "Hello from child via pipe()";
        write(pfd[1], msg, strlen(msg) + 1);
        close(pfd[1]);
        printf("Child PID=%d, Parent PID=%d executing uname -s via execvp()\n", getpid(), getppid());
        char *args[] = {"uname", "-s", NULL};
        execvp("uname", args);
        _exit(1);
    } else if (pid > 0) {
        close(pfd[1]);
        char buffer[128];
        ssize_t n = read(pfd[0], buffer, sizeof(buffer) - 1);
        if (n > 0) {
            buffer[n] = '\0';
            printf("Parent PID=%d received from pipe: %s\n", getpid(), buffer);
        }
        close(pfd[0]);
        wait(NULL);
        unlink("syscall_sample.txt");
    }

    return 0;
}
