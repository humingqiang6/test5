// PlayerInputHandler.h
// A C++ class header for handling player input in Unreal Engine

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "okTaBuvHlqKL.generated.h"

UCLASS()
class APlayerInputHandler : public APlayerController
{
    GENERATED_BODY()

public:
    // Constructor
    APlayerInputHandler();

    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

    // Called every frame
    virtual void Tick(float DeltaTime) override;

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

    // Base turn rate, in deg/sec. Other scaling may affect final turn rate.
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = Camera)
    float BaseTurnRate;

    // Base look up/down rate, in deg/sec. Other scaling may affect final rate.
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = Camera)
    float BaseLookUpRate;

protected:
    // Input binding functions
    void MoveForward(float Value);
    void MoveRight(float Value);
    void Turn(float Rate);
    void LookUp(float Rate);
    void Jump();
    void StopJumping();
    void Crouch();
    void UnCrouch();

private:
    // Movement variables
    bool bIsCrouched;
};