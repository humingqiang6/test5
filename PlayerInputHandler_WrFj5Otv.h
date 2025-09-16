// PlayerInputHandler_WrFj5Otv.h
// Header file for the player input handler class

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "PlayerInputHandler_WrFj5Otv.generated.h"

/**
 * Player input handler class that manages player input bindings and actions
 */
UCLASS()
class PlayerInputHandler : public APlayerController
{
    GENERATED_BODY()

public:
    // Constructor
    PlayerInputHandler();

    // Called to bind functionality to input
    virtual void SetupInputComponent() override;

protected:
    // Input functions
    UFUNCTION()
    void MoveForward(float Value);

    UFUNCTION()
    void MoveRight(float Value);

    UFUNCTION()
    void Turn(float Rate);

    UFUNCTION()
    void LookUp(float Rate);

    UFUNCTION()
    void Jump();

    UFUNCTION()
    void StopJumping();
    
    // Base turn rate for smooth turning
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    float BaseTurnRate = 45.0f;

    // Base look up rate for smooth camera movement
    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Input")
    float BaseLookUpRate = 45.0f;
};