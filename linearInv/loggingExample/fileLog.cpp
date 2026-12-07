#include "spdlog/sinks/basic_file_sink.h"
#include "spdlog/spdlog.h"
#include "spdlog/sinks/rotating_file_sink.h"
#include <iostream>

int main() 
{

    auto logger = spdlog::basic_logger_mt("basic_logger", "logs/basic-log.txt");
    logger->flush_on(spdlog::level::trace);
    logger->info("Welcome to spdlog!");
    logger->error("Some error message with arg: {}", 1);
    
    logger->warn("Easy padding in numbers like {:08d}", 12);
    logger->critical("Support for int: {0:d};  hex: {0:x};  oct: {0:o}; bin: {0:b}", 42);
    logger->info("Support for floats {:03.2f}", 1.23456);
    double yy = 234.2;
    logger->warn("Easy padding in numbers like {0:08d},xxx {1:03.2f}", 12, yy);

    auto max_size = 1024*1024;
    auto max_files = 1;
    auto logger2 = spdlog::rotating_logger_mt("some_logger_name", "logs/rotating.txt", max_size, max_files);
    logger2->flush_on(spdlog::level::trace);
    logger2->info("Welcome to spdlog!");

    
    spdlog::info("Welcome to spdlog!");
    spdlog::error("Some error message with arg: {}", 1);
    
    spdlog::warn("Easy padding in numbers like {:08d}", 12);
    spdlog::critical("Support for int: {0:d};  hex: {0:x};  oct: {0:o}; bin: {0:b}", 42);
    spdlog::info("Support for floats {:03.2f}", 1.23456);
}